# PulpCon Process Guide

## Overview

This guide documents how to organize Pulp's yearly conference, PulpCon.

Alongside the guide, there are artifacts from some of previous editions under `editions/{year}/`.
These may be used as reference/base for the next edition.

There are also `scripts/` which contains possibly useful automation.

## Private assets

Some private assets are available on the project's internal drive. Make sure you can
access these locations:

### PulpCon directory

For each edition: `PulpDrive / Pulp Community / PulpCon{Year}`

### Access permissions

`PulpDrive / Staffing / Pulp Admin Access`

## Timeline

For a November event, start planning in August:

1. **Aug** [Pre-CfP](#pre-cfp): Review feedback, form the committee, choose a week, and open the call for proposals.
1. **Sep** [While the CfP is open](#while-the-cfp-is-open): Promote the call and collect proposals.
1. **Oct** [Post-CfP](#post-cfp): Prepare and promote the schedule and event materials.
1. **Nov** [During the event](#during-the-event): Conduct and record the event.
1. **Nov** [Post-Event](#post-event): Wrap up communications and document the edition and feedback.

## Committee

- **Organizer:** <organizer>
- **Assistant:** <assistant>
- **Presenter:** <presenter>
- **Video assistant:** <video-assistant>

## Process Checklist

Role prefixes: **ORG** = Organizer, **AST** = Assistant, **PRE** = Presenter, **VID** = Video assistant.
Fill in the output artifact links for each edition as they become available.

### Pre-CfP

- [ ] **ORG:** [Review previous feedback](#review-previous-feedback)
- [ ] **ORG:** [Form the committee and assign roles](#form-the-committee)
- [ ] **ORG:** [Elect the event week](#elect-event-week)
- [ ] **ORG:** [Open the CfP and announce the deadline](#open-cfp)

Outputs:

1. [Planning workbook]()
1. [Week election]()
1. [Call for proposals]()

### While the CfP is open

- [ ] **ORG:** [Promote the CfP](#promote-cfp)
- [ ] **ORG:** [Close the CfP](#close-cfp)

Outputs:

1. [Closed call for proposals post]()
1. [Documentation banner addition PR]()

### Post-CfP

- [ ] **ORG:** [Create and validate the schedule](#create-and-validate-the-schedule)
- [ ] **ORG:** [Create, publish and promote schedule](#create-and-publish-event-artifacts-and-promote-the-schedule)
- [ ] **ORG:** [Send meeting invitations to speakers](#send-meeting-invitations-to-speakers)

Outputs:

1. [Schedule]()
1. [Welcome slides]()
1. [Meeting]()
1. [Feedback survey]()
1. [YouTube playlist]()
1. [Schedule announcement]()

### During the event

- [ ] **PRE:** [Conduct the event](#conduct-the-event)
- [ ] **VID:** [Record and upload each session](#record-and-upload-each-session)

Outputs:

1. [Schedule with presentation slides]()
1. [Recordings playlist]()

### Post-Event

- [ ] **ORG:** [Remove event announcements](#event-communication-teardown)
- [ ] **ORG:** [Publish a thank-you post](#publish-a-thank-you-post)
- [ ] **ORG:** [Export the survey responses](#export-the-survey-responses)
- [ ] **ORG:** [Document the edition](#document-the-edition)

Outputs:

1. [Thank-you post]()
1. [Survey responses]()
1. [Edition records and organizer feedback]()
1. [Documentation banner removal PR]()

## How-To

### Review previous feedback

1. Review the previous edition's survey in the [PulpCon directory](#pulpcon-directory)
1. Review the [organizer feedback](self-feedback.md)
1. Create the workbook for the year
   - Recommendation: use this file as a template and work in hackmd for easy sharing
   - Review the process checklist and add/modify based on feedback and discussions

### Form the committee

Assign the following roles and confirm access to the tools each person needs.
See [access permissions](#access-permissions).

The same person can accumulate more than one role, but let's try not to.

- **Organizer:** Lead the process, arrange community posts, and create and manage the
  calendar event.
  - Required access: Pulp's HackMD workspace
- **Assistant:** Collaborate with the organizer on planning and coordination.
- **Presenter:** Host the event, introduce speakers, keep time, share the schedule and
  welcome slides, and remind people about the survey and slides.
- **Video assistant:** Manage recordings.
  - Required access: Pulp's YouTube channel and the recordings Drive folder (the creator
    of the event meeting owns the recordings).

### Elect event week

1. Identify candidate weeks, considering holidays and other events.
1. Poll the community on Discourse and choose a week based on availability.
   E.g: [2026 week election](editions/2026/discourse-week-election.md).

### Open CfP

Post the call for proposals on Discourse with the event dates, submission deadline,
and instructions for submitting a talk.
E.g: [2026 call for proposals](editions/2026/discourse-call-for-proposals.md).

### Promote CfP

- Share the call on community channels and at relevant project and integration meetings.
- Pin the CfP post on Discourse.
- Add a banner to the project documentation linking to the CfP; see the
  [banner addition PR](https://github.com/pulp/pulp-docs/pull/211) as an example.
- Encourage community members to submit proposals and brainstorm possible topics.
- Remind the community of the deadline two weeks and one week before it closes.

### Close CfP

Announce that submissions are closed on the original Discourse thread and unpin the CfP.

### Create and validate the schedule

Arrange the submitted talks into time slots, allowing for the speakers' availability.
Contact speakers individually to confirm their participation and adjust the draft as needed.
See the [2026 planning workbook](editions/2026/WORKBOOK.md) for an example.

### Create and publish event artifacts and promote the schedule

Use the validated schedule and previous editions' artifacts as inputs.

Create and publish the public schedule, welcome slides, meeting link, feedback survey,
and YouTube playlist. Include the meeting, survey, and playlist links in the schedule.
See the [2026 schedule](editions/2026/hackmd-schedule.md) and
[welcome slides](editions/2026/hackmd-welcome-screen.md) for examples.

Publish and pin a Discourse announcement linking to the schedule, and promote it through
community channels, including Matrix and Slack. Update the documentation banner to link
to the schedule. See the
[2026 schedule announcement](editions/2026/discourse-schedule-announce.md).

### Send meeting invitations to speakers

Collect speakers' email addresses privately, then invite them to the calendar event.
Include the meeting and schedule links.

### Conduct the event

Welcome attendees, introduce speakers, keep sessions on time, and moderate discussion
and questions. Share the schedule and welcome slides. Ask speakers for their slides and
add them to the public schedule. Share the survey link and remind attendees to complete
it at the end of the event.

### Record and upload each session

Start the recording for each session and upload it to the project's YouTube channel.
Add the recordings to the event playlist. After the event, check that all session
recordings have been uploaded and are in the playlist.

### Event communication teardown

Unpin the schedule announcement on Discourse and remove other event announcements,
including pinned Matrix posts and the project website or documentation banner, where
applicable. See the [banner removal PR](https://github.com/pulp/pulp-docs/pull/212)
as an example.

### Publish a thank-you post

Thank attendees and speakers on Discourse and include the survey link. See the
[2024 final post](editions/2024/discourse-final-post.md).

### Document the edition

Open a pull request with event artifacts in `editions/{year}/` and add organizer
feedback to [self-feedback](self-feedback.md).

To archive the raw content of a Discourse post, replace `t/{slug}/{id}` with `raw/{id}`:

```text
https://discourse.pulpproject.org/t/virtual-pulpcon-2026-final-schedule/2517
https://discourse.pulpproject.org/raw/2517
```

### Export the survey responses

Export the form responses into a readable format and save them with the edition's
survey materials in the [PulpCon directory](#pulpcon-directory).
