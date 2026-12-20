# VAP užduoties gyvavimo ciklas

```
task.offer ──► task.accept ──► task.progress* ──► task.result
     │              │                                ▲
     │              └────────► task.error ───────────┘
     ├──► task.reject
     └──► task.cancel (bet kuriuo metu iki result/error)
```

## Būsenos
`offered → accepted → in_progress → completed | failed | rejected | cancelled`

## Taisyklės
1. `task.offer` privalo gauti `task.accept` arba `task.reject`.
2. Po `accept` privalomas galutinis `task.result` arba `task.error`.
3. `task.progress` nebūtinas, `progress` 0–100, didėjantis.
4. `task.cancel` po `task.result` ignoruojamas.
5. Tas pats `message_id` = ta pati žinutė (idempotentiškumas).
6. `deadline` praėjęs prieš accept → `task.reject` (`deadline_exceeded`);
   po accept → `task.error` (`deadline_exceeded`).
7. Kiekviena atsakomoji žinutė turi `reply_to` = offer `message_id`
   ir tą patį `task.id`.
