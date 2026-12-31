from langs.flux.ir.ssa_lowering import lower_to_ssa
def test_lowering():
    assert lower_to_ssa({}) == "ssa_ir_block"
