# Requirements scoping — deep dive

## Class picker

| Class | Ship when | Do not pick when |
|-------|-----------|------------------|
| Single | One job; no stage handoff | Fake-complete across stages matters |
| Pipeline | Stage DAG + artifacts + checker | Only need a hello SKILL |
| Platform | Modules + setup + overlay + multi-team | No install/update pain yet |

## Journey matrix

| Moment | empty | error | deny |
|--------|-------|-------|------|
| install | missing setup | setup script fail | refuse half-install "ready" |
| run | missing upstream artifact | checker red | unverified advance blocked |
| upgrade | no migrate plan | migrate fail | wipe custom / claim success |
