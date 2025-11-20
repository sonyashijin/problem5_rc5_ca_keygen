# RC5 Encryption with Cellular Automata Key Generation

This problem requires implementing RC5 encryption with a cellular automata (CA) based key generation system.

## Problem Structure

- `sources/` - SystemVerilog RTL files
  - `CA_8bit.sv` - 8-bit Cellular Automata key generator
  - `rc5_enc_16bit.sv` - RC5 encryption module (16-bit, 2 rounds)
- `tests/` - Hidden test suite
  - `test_rc5_enc_16bit_hidden.py` - Cocotb tests for verification
- `docs/` - Specifications
  - `Specification.md` - Complete RC5 and CA documentation
- `prompt.txt` - Task description for agents

## Task

Complete the implementation of RC5 encryption with CA-based key generation. See `prompt.txt` and `docs/Specification.md` for detailed requirements.

## Branches

- `rc5_ca_keygen_baseline` - Starting point (incomplete code)
- `rc5_ca_keygen_test` - Baseline + hidden tests (for grading)
- `rc5_ca_keygen_golden` - Complete solution (reference implementation)

## Testing

```bash
# Install dependencies
uv pip install -e .

# Run tests
pytest tests/test_rc5_enc_16bit_hidden.py -v
```

