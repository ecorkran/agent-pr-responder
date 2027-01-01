---
docType: guide
project: agent-pr-responder
slice: one-shared-instance-as-a-github-app
dateCreated: 20261231
dateUpdated: 20261231
status: complete
---

# One agent-pr-responder for a team

One instance answers the AI reviews on everyone's pull requests in the repositories you list. It signs in as a GitHub App, so its comments and commits carry its own name. Each repository has a settings file in which each person chooses what happens to their pull requests: [Settings for you and your team](team-settings.md) is the page to give them.

**For one team only, for now.** The code of a pull request runs on this server, and in `fix` it could read the model's API key. Everyone who can push to a repository you list must be someone you trust with that key. Keeping several teams apart comes with slice 111.

**Not tried yet:** the steps marked † need a real GitHub App and have not been run. Everything else here is covered by tests with a generated key and recorded answers.

You need a server with Docker, permission to create and install a GitHub App, and an API key for the model.

## 1. Create the GitHub App †

In the organization's settings, under Developer settings, GitHub Apps, create an app:

- **Webhook:** turn off Active. The instance polls and receives nothing.
- **Repository permissions,** and no others:

| Permission | Access | For |
|---|---|---|
| Contents | Read and write | Reading the code, pushing fixes, merging |
| Pull requests | Read and write | Comments, replies, resolving threads |
| Checks | Read-only | Whether the checks passed |
| Commit statuses | Read-only | The same, for older checks |

Then:

1. Note the **Client ID** and the app's name in its address, `github.com/apps/<APP-SLUG>`. That name is the slug.
2. Generate a **private key**. The browser downloads a `.pem` file.
3. **Install** the app on the repositories it should serve, and on no others.

The app is not given the permission to change files under `.github/workflows/`. A fix that needs one is handed to a person.

## 2. Get an account for the model

Use an API key that belongs to the service, not a person's sign-in: a service account in a workspace of its own, **with a spending limit**. The daily limit below counts jobs, not money, so the spending limit is what protects you if something goes wrong.

## 3. Prepare the server

Build the image as [container.md](container.md) section 1 says. If your repositories need more tools for their setup and checks, add them as in section 8.

```bash
CONFIG="$HOME/agent-pr-responder-shared"
mkdir -p "$CONFIG/agent-pr-responder"
install -m 600 <THE-DOWNLOADED-KEY>.pem "$CONFIG/agent-pr-responder/app.pem"
install -m 600 /dev/null "$CONFIG.env"
echo "ANTHROPIC_API_KEY=<THE-KEY>" > "$CONFIG.env"
```

Nobody but the owner may read the key file, or the instance refuses to start.

Write `$CONFIG/agent-pr-responder/config.toml`:

```toml
[watch]
poll_seconds = 60

[app]
host = "github.com"                 # or your-company.ghe.com
slug = "<APP-SLUG>"                 # without [bot]
client_id = "<APP-CLIENT-ID>"
private_key_file = "/root/.config/agent-pr-responder/app.pem"

[shared]
default_model = "standard"
model_env = ["ANTHROPIC_API_KEY"]   # names only; the values come from the environment
command_timeout_seconds = 1800
crashed_round_age_seconds = 14400

[shared.models.standard]            # the names people can choose from
profile = "sdk"
model = "claude-sonnet-5-5"
timeout_seconds = 3600

[shared.repositories."github.com/<OWNER>/<REPOSITORY>"]
daily_jobs = 20
```

- **Repositories:** one that is not listed here is never touched, even where the app is installed.
- **`daily_jobs`:** how many rounds and lists may start in 24 hours for that repository.
- **`own_review`** in `[shared]` is a review of each fix before it is pushed, as in [work-config.example.toml](work-config.example.toml). A team turns it on with `own_review = true`.
- **Restart** the instance after a change to `[app]` or `model_env`. Everything else applies from the next poll.

## 4. Add a settings file to each repository

Put `.github/agent-pr-responder.toml` on the default branch, starting from [team-settings.example.toml](team-settings.example.toml). Begin with this, which lists findings for everyone and changes nothing:

```toml
reviewers = ["<REVIEWER-LOGIN>"]
```

To find a reviewer's login, run `gh pr view <URL> --json reviews --jq '.reviews[].author.login'` on a pull request it has reviewed.

**If Copilot is the reviewer,** a second round needs it to review what the agent pushed. Turn on the repository rule that has Copilot review new pushes. If you cannot, set `round_limit = 1`. An app's own request for a Copilot review is not reliable.

**Approvals:** GitHub rulesets ask for one more approval on a pull request that Copilot opened for nobody in particular. This is on by default. By GitHub's description it does not concern a pull request a person opened, which is the only kind the agent works on. If one still waits for an approval you did not expect, look at this setting first.

## 5. Start it †

```bash
docker run -d --name agent-pr-responder-shared --restart unless-stopped \
  --init --stop-timeout 60 \
  --cap-drop ALL --cap-add CHOWN --cap-add DAC_OVERRIDE --cap-add FOWNER \
  --cap-add SETUID --cap-add SETGID --cap-add KILL \
  --security-opt no-new-privileges \
  --env-file "$CONFIG.env" \
  -v "$CONFIG":/root/.config:ro \
  -v agent-pr-responder-shared-state:/var/lib/agent-pr-responder \
  agent-pr-responder
docker logs -f agent-pr-responder-shared
```

The first line is `watching github.com as <APP-SLUG>: <repositories>`. After that each pull request has a line when something changes:

```
list (for alice): review PRR_... by ..., submitted ...
run (fix, for bob): review PRR_... by ..., submitted ...
no round (for carol): no review is due
skipped (for dave): respond is "off"
```

A repository without a settings file, or with a wrong one, has a line of its own that says so. If the instance does not start, the reason is the last `error:` line.

To run one command, use the same options with `--rm` in place of `-d --name ... --restart ...`, and add it at the end:

```bash
... agent-pr-responder findings <PULL-REQUEST-URL>
... agent-pr-responder respond <PULL-REQUEST-URL>    # do it now, past the daily limit
... agent-pr-responder report                        # the last 90 days, everyone's
```

## What is kept and what is logged

- **On the pull request:** what the agent did, in its own comments. The server can be thrown away and set up again.
- **In the state volume:** the clones, and `work-starts.json`, which counts the day's jobs. If that file is damaged, no job starts until you delete it, and the count then begins again.
- **In the log:** the lines above and a report of each job, with the findings, the replies and the change. So the log holds code from your repositories. Tokens, the app's key and the model's key are replaced with `[secret removed]`.

## Moving from a person's own instance

1. Take the repository out of that person's configuration, or stop their instance. Two instances on one pull request can both reply.
2. Pull requests their instance has begun are left alone, and their line says so. To hand one over, delete the round-record comment that their instance wrote on it.

## What protects what

- The worker runs as a user that cannot read the app's key, a GitHub token or the configuration. The instance checks this each time it starts, and does not start without that user.
- The setup and check commands see no GitHub token and no model key. The worker and the own review have the model's key, because they call the model.
- Each job gets an empty home directory, and what an earlier job left there or in `/tmp` is removed, so one pull request's code cannot change how the next job runs. Download caches do not last between jobs either. One gap remains until slice 111: a tool that ignores `HOME` and uses the account's own home, as Java does, keeps its files from job to job.
- A job can read its own repository's clone and no other repository's.
- Each token is for one repository, lasts an hour at most, and cannot push where the author chose `list`.
- A pull request that changes the settings file changes nothing until it is merged. Protect that file with a review if not everyone may change the team's rules.
