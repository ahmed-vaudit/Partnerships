# Set up your own

Take the whole model, a bundle or one playbook. You need a Claude plan that supports plugins.

**Keep your filled-in version private.** It will contain your details, so don't push it back here.

## Choose what to take

| Take | You get | Choose it if | Must have |
|---|---|---|---|
| **critic** | Razor and the review process | You already use Claude and want its work checked | Nothing. A memory doc helps |
| **starter** | Chief, Scout, Envoy, Razor | You want the team model without the full cast | Memory doc, email |
| **council** | Chief, Apex, Razor | You want plans and decisions tested | Memory doc. CRM helps |
| **outreach** | Scout, Envoy, Sentinel | You find and contact companies | Email. CRM helps |
| **revenue** | Apex, Ledger, Clause, Compass, Abacus | You run sales, deals or accounts | CRM |
| **crm** | Ledger and the CRM management system | Your CRM is messy | CRM |
| **content** | Quill, Muse, Forge | You write posts, talks or decks | Writing samples |
| **travel** | Voyager | You travel or attend events often | Calendar |
| **full** | Everything | The starter has proved useful | Memory doc, email, calendar, CRM |
| **One playbook** | A single method, such as scoring or deal terms | You like one idea | Nothing |

New to this? Start with **critic** or **starter**.

Only **starter**, **council** and **full** include Chief, who routes work. Chief only knows the agents in its own bundle. For any you add separately, ask for an agent by name: "Have Scout research this company."

You can install bundles side by side if they don't share an agent. Check the "You get" column first. If two of them share one, you'd have it twice, so take **full** instead. **Outreach**, **revenue**, **crm**, **content** and **travel** don't include the critic, so add **critic** to check their work.

## Before you build

**Memory doc.** Copy [the template](../templates/memory-doc.md) into a document Claude can open, such as a Google Doc. Fill in **Approved facts**, **Voice** and **Priorities** first. For Voice, use five to ten messages you wrote yourself, not AI drafts.

**Blanks to fill in.** Do these before building, if you're taking them:

| File | Add |
|---|---|
| [company-facts](../skills/company-facts/SKILL.md) | What your company does and the claims it can make |
| [market-watch](../skills/market-watch/SKILL.md) | Who and what to follow |
| [ideal-profile](../skills/ideal-profile/SKILL.md) | Your own criteria and points. The defaults suit resellers and referrers |
| [sales-playbook](../skills/sales-playbook/SKILL.md) | Goal, quality account, segment, motion and who approves prices |
| [fintech-ai-startup](../skills/strategy-session/references/fintech-ai-startup.md) | Nothing if you are one. Otherwise replace it with your own context |

**Different tools?** The critic's tool list names Google Drive, Gmail, HubSpot, Slack and Granola. If you use others, edit the `tools:` line in [razor.md](../agents/razor.md) and keep it read-only.

## Easiest way: ask Claude to build it

1. On GitHub, choose **Code**, then **Download ZIP**.
2. Attach the ZIP to a new Claude chat that can run code and create files.
3. Paste this and fill in the brackets:

```
Read CLAUDE.md in the attached repo, then build me the [starter] bundle.
My name is [name], my role is [role], my company is [company].
My memory doc is [link, or "I don't have one yet"].
Send me the plugin file and tell me what to connect.
```

4. Open the file Claude sends and accept it. If you don't see that option, try **Plugins** in Claude's sidebar, or ask whoever manages your Claude account.
5. Start a **new chat**. A chat that is already open may not pick it up.

## Or build it yourself

This needs Python 3. From the repo folder:

```
python3 scripts/build.py --list
python3 scripts/build.py starter --owner "Your name" --role "Your role" --company "Your company" --memory "Link to your memory doc"
python3 scripts/build.py critic --memory "Link to your memory doc"
python3 scripts/build.py --skill ideal-profile
```

The result is in `dist/`. A bundle is a `.plugin` file and a single playbook is a `.skill` file. Open either one in Claude and accept it.

## After you install

1. **Connect your tools,** starting with the one that holds your memory doc. Give each the least access that works.
2. **Test reading:** "Open the memory doc and tell me my top priority."
3. **Test writing:** ask Claude to add a test line to the doc and remove it. Some connectors can't edit files they didn't create. If this fails, have Claude create the doc, then rebuild with the new link.
4. **Fill the gaps:** with starter, council or full, say "Set up the team." It looks through your tools, then asks short questions.
5. **Try a first task** that is real but low risk: "Have Scout research this company and Envoy draft a first message."
6. **Check the result.** Nothing should have been sent. If you have the critic, the reply should say the work was reviewed.
7. **Correct it.** Say what you'd change and why.

To test the critic, use the [sample cases](../examples/critic-test.md). For scheduled work, see the [ready-made prompts](../examples/scheduled-prompts.md).

## If something goes wrong

| Sign | Likely cause |
|---|---|
| Generic, forgetful answers | The memory doc won't open. Check the link and access |
| An agent isn't recognized | The plugin wasn't accepted, or you're in an old chat |
| Drafts sound wrong | Voice is empty or built from AI drafts |
| The critic never runs | Ask "was this reviewed?" and check that the plugin is on |
| Two versions of one agent | Two bundles share it. Remove one |

## Changing this repo

1. Run `python3 scripts/test_repo.py`. It builds every bundle and playbook and reports problems.
2. Run `python3 scripts/check_private.py --words "Name,Company,Client"`. It looks for emails, private links, phone numbers and the words you list.
3. Read your changes yourself. A script can't recognize every private detail, and it doesn't check git history. Every commit shows an author name, email and account.
4. Get the repo owner's approval before uploading anything.
