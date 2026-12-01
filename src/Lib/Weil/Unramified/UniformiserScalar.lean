import Lib.ClassField.HeckeL.AutCharLFunction -- Modified in rh-compact from lsernau/grh-lean (Apache-2.0)
noncomputable def AutChar.frobValue {E:Type} [Field E] [CMType E] [WeilData E] (a:AutChar E) n [Fintype n] w:=(a.spaceChar (Fintype.card n)).atUnif w * √w.q^Fintype.card n
