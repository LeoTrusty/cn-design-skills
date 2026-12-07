# Orchestration — deep dive

## Verified gate

```text
stage work → checker (structure) → verifier (judgment) → [next | stop]
```

Either red → fix loop under retry cap → stop or waive (logged).

## Stop conditions (pipeline)

1. User says stop / only this step  
2. `--stop-after` stage verified  
3. Verification fails after N fix rounds without waive  
4. Stage cannot produce artifact  
5. Irreversible action lacks explicit yes  
6. Terminal stage done  

## Continuation chain sketch

```text
pm → architect → (ui?) → review → tasks → (dev) → qa → ship
```

Optional skips are **named flags**, not silent jumps.
