# VELORA / VAP v1.0.0

Pirmas leidimas. IVA · ISA · IRA — Find · Verify · Execute.

## Kalba
- Gramatika 1.0, žodynas leidimas 1.1: 110 857 įrašai
  (657 branduolys + 200 prioritetiniai + 10 000 plėtra + 100 000 DML6)
- 120 kalbos testų, gramatikos validacija, AI system prompt

## VAP — Velora Agent Protocol 1.0
- Specifikacija: agent identity, discovery, 17 kanoninių žinutės tipų,
  task lifecycle, security, transportas (REST/WebSocket/webhooks/async)
- JSON schemos: MESSAGE, AGENT, TASK; 14 klaidų kodų
- SDK: Python ir TypeScript, be priklausomybių, interoperabilumas patikrintas
- Validatorius su būsenų sekos tikrinimu
- 20 automatinių testų, visi praeina; dviejų agentų integracijos pavyzdys
- Governance, MIT licencija, roadmap, CLAUDI integracijos architektūra

## Apribojimai
- Registry/Bus — in-memory reference implementation
- Parašai: HMAC pavyzdys; Ed25519 planuojama 1.1/2.0
- Mokėjimai: tik specifikacija, privalomas žmogaus patvirtinimas
