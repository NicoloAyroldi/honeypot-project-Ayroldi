# Progetto Honeypot:
# Stack utilizzato: Cowrie + GUI (Kibana) + SIEM

# Obiettivo
Honeypot SSH con raccolta eventi e interfaccia grafica.
Pipeline: Cowrie -> Filebeat -> Logstash -> Elasticsearch -> Kibana
Per invio SIEM: Logstash -> via Syslog

I log reali resteranno sulla VPS. Su GitHub andrà: solo codice, config template, docs.

# Avvio (VPS)
1) Copia env:
   cp .env.example .env
2) Avvia:
   docker compose up -d
3) Verifica:
   docker ps

## GUI (Kibana) in sicurezza
Kibana è esposta solo su 127.0.0.1 della VPS.
Si accede tramite tunnel:
ssh -L 5601:localhost:5601 user@IP_VPS
Poi si apre: http://localhost:5601

# Indice
In Kibana bisogna utilizzare l'index pattern: cowrie-*

# SIEM
Per inviare al SIEM (syslog):
cp infra/logstash/pipeline/99-siem-output.conf.example infra/logstash/pipeline/99-siem-output.conf
Configura .env (SIEM_HOST/SIEM_PORT/SIEM_PROTO) e riavvia:
docker compose restart logstash
