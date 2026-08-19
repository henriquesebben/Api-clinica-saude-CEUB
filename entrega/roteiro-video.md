# Roteiro do vídeo de apresentação — Clínica Saúde (máx. 5 min)

Dica geral: grave a tela (OBS ou Loom) mostrando o navegador com o app rodando em
http://localhost:3000, o Swagger em http://localhost:8000/docs, e por alguns
segundos o código/estrutura no editor. Fale enquanto navega — não precisa
decorar, só seguir os pontos.

---

## 0:00 – 0:30 | Introdução (30s)

> "Olá, meu nome é Henrique Sebben. Este é o Projeto 04 da disciplina:
> um sistema de agendamento de consultas para uma clínica, com frontend,
> backend e banco de dados rodando em containers Docker.
> É a evolução do Projeto 03, agora com PostgreSQL no lugar de
> armazenamento local em arquivo."

---

## 0:30 – 1:10 | Arquitetura e tecnologias (40s)

*(Mostre rapidamente a estrutura de pastas no editor ou no GitHub)*

> "O projeto tem três partes: um frontend em HTML, CSS e JavaScript puro,
> servido pelo Nginx; um backend em Python com FastAPI, que expõe a API
> REST; e um banco PostgreSQL. Tudo isso é orquestrado por um único
> docker-compose.yml, que sobe os três containers com um comando:
> `docker compose up --build`."

*(Opcional: mostrar rapidamente `docker compose ps` no terminal com os 3
containers healthy/up)*

---

## 1:10 – 3:00 | Demonstração — Agendar consulta (1min50s)

*(Navegador em http://localhost:3000, aba "Agendar Consulta")*

> "Vamos ver funcionando. Na tela inicial eu escolho a especialidade —
> por exemplo, Cardiologia — e o sistema carrega os profissionais
> disponíveis para essa especialidade."

*(Selecione especialidade → profissional)*

> "Ao escolher o profissional, o sistema busca no banco de dados os
> horários disponíveis dele, já agrupados por data, para os próximos
> dias úteis."

*(Clique em um horário)*

> "Seleciono um horário, preencho meu nome e CPF..."

*(Preencha nome e CPF, clique em Confirmar Agendamento)*

> "...e confirmo. O agendamento é criado no banco e esse horário some da
> lista de disponíveis, para não haver duplo agendamento."

---

## 3:00 – 4:00 | Demonstração — Consultar e cancelar (1min)

*(Vá para a aba "Meus Agendamentos")*

> "Na aba 'Meus Agendamentos', consulto pelo CPF que acabei de usar..."

*(Digite o CPF, clique em Buscar)*

> "...e aparece o agendamento que criei, com status Ativo. Se eu quiser
> cancelar, basta clicar em Cancelar..."

*(Clique em Cancelar, confirme)*

> "...o status muda para Cancelado, e o horário volta a ficar disponível
> automaticamente para outros pacientes."

---

## 4:00 – 4:35 | Backend / banco de dados (35s)

*(Abra http://localhost:8000/docs)*

> "No backend, a API é documentada automaticamente com Swagger — dá para
> ver e testar todos os endpoints aqui: especialidades, profissionais e
> agendamentos, com métodos GET, POST e PATCH."

*(Opcional: mostrar rapidamente uma tabela no banco via `docker exec` +
`psql`, se quiser reforçar que os dados persistem no PostgreSQL)*

---

## 4:35 – 5:00 | Encerramento (25s)

> "Esse é o sistema completo: frontend, API e banco de dados, todos
> containerizados com Docker Compose, prontos para subir com um único
> comando. O código está disponível no GitHub, no link que deixei na
> descrição. Obrigado!"

---

## Checklist antes de gravar

- [ ] `docker compose up --build` rodando sem erros (3 containers up)
- [ ] Navegador aberto em http://localhost:3000
- [ ] Aba extra com http://localhost:8000/docs
- [ ] CPF de teste anotado para não travar na hora
- [ ] Microfone testado (sem ruído/eco)
- [ ] Cronômetro visível ou app de gravação mostrando o tempo (ficar ≤ 5min)
