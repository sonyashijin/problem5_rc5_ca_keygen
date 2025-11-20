import os
import warnings
import cocotb_test.simulator
import pytest

# Suppress deprecation warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)

@pytest.mark.parametrize("toplevel_lang", ["verilog"])
def test_rc5_enc_16bit(toplevel_lang):
    sim_build = os.path.join("sim_build", "rc5_enc_16bit")
    
    cocotb_test.simulator.run(
        verilog_sources=[
            "/workdir/rtl/CA_8bit.sv",
            "/workdir/rtl/rc5_enc_16bit.sv"
        ],  # Both files needed for this problem!
        toplevel="rc5_enc_16bit",
        module="test_rc5_enc_16bit",
        toplevel_lang=toplevel_lang,
        sim="icarus",
        sim_build=sim_build,
    )

