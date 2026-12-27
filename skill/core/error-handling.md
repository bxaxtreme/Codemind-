# Error Handling

Catch only errors that can be handled meaningfully. Preserve original causes and useful diagnostic context without leaking secrets. Do not use broad catches to hide failures. Validate untrusted input at boundaries. Keep user-facing messages actionable and internal diagnostics appropriately detailed. Follow the language/framework's established error model.