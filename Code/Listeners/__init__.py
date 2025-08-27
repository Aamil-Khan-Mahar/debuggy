r"""
This module contains two Listener classes that listen for new bug reports.

`EmailListener Class:`
    - Listens for new bug reports sent via email.
    - Intended for `external users` to report bugs.
    - Uses the `IMAP` protocol to connect to the mailbox.
    - Listens for new emails every 15 seconds.
    - Adds bug reports to the `reports` list.
    - Sends new bug reports to the receiver (`LLM_Thread`).
    - Sends to socket `127.0.0.1:4091`.
    
Example Usage::
```python
from DeBuggy.Code.Listeners import EmailListener
email_listener = EmailListener()
email_listener.connect()
```
`SlackListener Class:`
    - Listens for new bug reports sent via Slack.
    - Intended for `internal users / Developers` to report bugs.
    - Uses the `Slack API` to connect to the workspace.
    - Listens for new messages every 15 seconds.
    - Adds bug reports to the `reports` list.
    - Sends new bug reports to the receiver (`LLM_Thread`).
    
Example Usage::
```python
from DeBuggy.Code.Listeners import SlackListener
slack_listener = SlackListener()
slack_listener.start()
```
"""

# from .EmailListener import EmailListener
# from .SlackListener import SlackListener

# __all__ = ['EmailListener', 'SlackListener']