import ssa;
test 'ssa_basic_block' {
  let b = ssa.Block('entry', []);
  assert(b.id == 'entry');
}
