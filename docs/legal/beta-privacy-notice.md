# dhnt beta privacy notice (DRAFT for owner review)

Status: draft written 2026-12-11 from the hosted hub's actual data flows (inventory on Sprint 839, story 792149ec). Not reviewed by a lawyer. Items marked **[OWNER]** need a decision before this goes live at https://ai.dhnt.io/privacy.

---

# Privacy notice (public beta)

Last updated: [OWNER: date of publication]

dhnt (DHNT Inc., "we") runs the hosted hub at ai.dhnt.io that connects your computers, your AI assistants and the people you work with. Bashy and Outpost, the programs you install, run on your own computers; your files and secrets stay there. This notice explains what the hosted hub collects, why, who else handles it, and what you can do about it. dhnt is a public beta: things change, and we will update this notice when they do.

## What we collect

**When you sign in.** You sign in with GitHub, Google or LinkedIn. We keep your email address, name, profile picture link, which provider you used, and (for GitHub) your username. We do not get or keep your password. For GitHub only, we keep your GitHub access token, encrypted, so the hub can check repository membership for features you turn on; you can revoke it at any time in your GitHub settings.

**About your computers.** When you pair a computer, the hub keeps its machine ID, operating-system user name and host name, its public IP address (updated while it is connected), basic system details, which apps you share from it, and whether it can be reached. This is how your assistants and the people you invite can find it.

**About the people you work with.** The members you invite (their email address, name, the circle and teams you put them in), invitations you send (including any note you write), and contact cards you or they choose to publish (name, email addresses, phone numbers, links, and who can see the card).

**Things you create through the hub.** Requests and "wishes" you send to shape an app, tasks and their notes, feed posts' headlines and links (not the full post), which posts you read or follow, reports you file, and feedback, including a redacted error sample when something fails.

**Messages.** Chat and meet messages between different computers or people are stored in storage you choose and own, such as your own private GitHub repository. [OWNER: confirm] While a message is on its way, a copy of up to 8 KB may be held in a delivery buffer for up to 7 days and is deleted once every recipient has received it.

**AI requests.** When an assistant asks the hub for an AI model, the hub sends the request to one of your own computers that can serve it. If none can, and you have added your own OpenAI key, the hub forwards the request, including the prompt, to OpenAI under your key; you can turn this off with the privacy setting. We keep usage counts (who, which model, how many tokens), not the prompts.

**Security and service logs.** For each sign-in and sign-out and for security-relevant actions we record your email, the action and the IP address. Our web server logs requests (IP address, page, status and timing). We use IP addresses to limit abuse.

**Cookies.** Only the ones the service needs: a sign-in session cookie (12 hours), a security token against cross-site forgery (12 hours), short-lived cookies that remember where to return after sign-in or a satellite sign-in (10 minutes), and a one-hour cookie for confirming sensitive actions. We use no advertising or analytics cookies and no tracking scripts.

## Why we use it

To sign you in and keep your account secure; to connect your computers, assistants and members; to deliver messages and invitations; to run the features you ask for; to limit abuse; and to fix problems. We do not sell your data, use it for advertising, or train AI models on it.

## Who else handles it

- **DigitalOcean** hosts the hub and its database (United States). [OWNER: confirm region list]
- **Cloudflare** sits in front of the hub for security and delivery.
- **Mailgun** sends invitation emails and alerts about your computers.
- **Amazon Web Services** holds the short-lived message delivery buffer. [OWNER: confirm it is enabled in production]
- **GitHub, Google and LinkedIn** handle sign-in; GitHub also holds message history in your own repository when you choose it.
- **OpenAI**, only when you have added your own key and no computer of yours can serve the request.
- **Google Fonts**: our web pages load fonts from Google, which sees your IP address. [OWNER: or self-host the fonts and drop this line]
- **Satellites**: when you sign in to a dhnt satellite run by someone else, we share your email, name, GitHub username and picture with that satellite so it can sign you in.

## How long we keep it

Account and membership data: while your account exists. Disconnected computers: removed 7 days after you delete them. Feed index entries: 30 days. Message delivery copies: until delivered, at most 7 days. Security logs, usage counts and server logs: [OWNER: set a period, e.g. 12 months; the service does not yet delete them automatically].

## Your choices and rights

You can remove members, computers and shares, and delete your own security log entries, at any time. To get a copy of your data, correct it, or delete your account and everything tied to it, email [OWNER: privacy@dhnt.io (create the alias) or another address]; during the beta we handle these requests by hand, within 30 days. Depending on where you live (for example in the EU, the UK or California) you may have further rights, including to object or to complain to your data protection authority.

## Children

dhnt is not for children under 16 [OWNER: 13 or 16], and we do not knowingly collect their data.

## Security

Passwords are never stored; stored keys and tokens are encrypted; connections are encrypted. No system is perfectly secure, and this is a beta.

## Changes and contact

We will post changes here and update the date above. Questions: [OWNER: contact address]. DHNT Inc., [OWNER: postal address].
