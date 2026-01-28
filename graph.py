def print_ascii_graph():
    print("""
                ┌───────────┐
                │   START   │
                └─────┬─────┘
                      │
                      ▼
           ┌────────────────────┐
           │  start_waiting     │
           │ (status=PENDING)  │
           └─────────┬─────────┘
                     │
                     ▼
        ┌──────────────────────────┐
        │  check_human_reply       │
        └───────┬─────────┬────────┘
                │         │
      human_replied     no_reply
                │         │
                ▼         ▼
              ┌────┐   ┌──────────────────┐
              │END │   │  check_timeout   │
                       └──────┬───────┬───┘
                              │       │
                         wait_more   send_bot_prompt
                              │       │
                              ▼       ▼
                        ┌───────────┐ ┌───────────────┐
                        │ wait_more │ │ send_bot_prompt│
                        └────┬──────┘ └───────┬───────┘
                             │                │
                             ▼                ▼
                            ┌────┐           ┌────┐
                            │END │           │END │
                            └────┘           └────┘
""")

# Call the function
print_ascii_graph()
