# Riemann Hypothesis (Compressed Human-Readable Lean 4 Edition) — Kernel-Verified Statements & Module Dictionary

- **Root Module:** `Main`
- **Live Modules:** `378` / `378`
- **Live Declarations:** `15851` / `18854`

## Pillar Overview

| Pillar | Modules | Live Declarations |
|---|---:|---:|
| `Lib.Adelic` | 41 | 1248 |
| `Lib.Analytic` | 2 | 64 |
| `Lib.CM` | 6 | 321 |
| `Lib.ClassField` | 33 | 1086 |
| `Lib.Cohomology` | 15 | 1237 |
| `Lib.Cyclotomic` | 1 | 41 |
| `Lib.DiscreteSeries` | 24 | 1028 |
| `Lib.GLn` | 6 | 200 |
| `Lib.GaloisRep` | 17 | 383 |
| `Lib.General` | 48 | 1245 |
| `Lib.LocalGL` | 9 | 423 |
| `Lib.PadicComparison` | 7 | 408 |
| `Lib.PadicHodge` | 16 | 1007 |
| `Lib.Shimura` | 26 | 1384 |
| `Lib.SiegelWeil` | 9 | 257 |
| `Lib.Weil` | 39 | 1501 |
| `Main` | 1 | 5 |
| `New.Columns` | 4 | 366 |
| `New.Core` | 1 | 11 |
| `New.Curve` | 1 | 13 |
| `New.Data` | 1 | 340 |
| `New.DiscreteSeries` | 2 | 82 |
| `New.Endgame` | 1 | 38 |
| `New.Exchange` | 8 | 363 |
| `New.Filling` | 17 | 785 |
| `New.Forms` | 1 | 24 |
| `New.Lift` | 4 | 218 |
| `New.Main` | 1 | 24 |
| `New.Patching` | 1 | 18 |
| `New.RealPlace` | 8 | 396 |
| `New.Rows` | 9 | 296 |
| `New.Seesaw` | 8 | 475 |
| `New.Selmer` | 6 | 321 |
| `New.SiegelWeil` | 1 | 9 |
| `New.Trace` | 3 | 96 |
| `New.TwistedHecke` | 1 | 138 |

## Lib.Adelic

### `Lib.Adelic.Adeles.AdditiveCharBasic`
- **Depends on (2):** `Lib.Adelic.Adeles.RationalPoints`, `Lib.General.NumberTheory.Embeddings`
- **Live Theorems (15):** `eq_of_ψf`, `one_le_prod_norm_Φ`, `trace_eq_sum_Φ`, `eq_1`, `continuous_stdAddChar`, `ψf_star`, `continuous_ψf`, `forall_ψf_mul_eq_one`, `psi_toAdele`, `exists_eq_emb_of_trace_rat`, `eq_zero_of_forall_stdAddChar_eq_one`, `mem_ratAdeles_of_psi` ...
- **Live Definitions (2):** `match_1_1`, `match_1_1`

### `Lib.Adelic.Adeles.AdditiveCharDefs`
- **Depends on (2):** `Lib.Adelic.Adeles.AdeleIdempotent`, `Lib.General.Groups.ValuationPair`
- **Live Theorems (22):** `instIsAddHaarMeasure𝔸fVolume`, `instT2Space𝔸f`, `fourierChar_eq_one`, `volume_Ô`, `instLocallyCompactSpaceSubtypeGeneralLinearGroupComplexMemSubgroupU`, `volume_LocInt`, `ψf_eq`, `instIsTopologicalRing𝔸`, `instLocallyCompactSpace𝔸`, `instSigmaFinite𝔸Volume`, `instBorelSpace𝔸`, `instSigmaFinite𝔸fVolume` ...
- **Live Definitions (5):** `instMeasureSpace𝔸f`, `volÔ`, `instMeasureSpaceLocField`, `stdAddChar`, `ψf`

### `Lib.Adelic.Adeles.AdeleIdempotent`
- **Depends on (2):** `Lib.Adelic.Adeles.CoprimeValuation`, `Lib.General.Analysis.OstrowskiTaussky`
- **Live Theorems (54):** `idem_of_mem`, `idem_apply`, `mem_nhds_zero_finAdele_iff`, `algebraMap_ResField_eq_zero`, `algebraMap_ResField_surjective`, `continuous_evalAt`, `instCountable_lib`, `isCompact_Ô`, `star_toAdele`, `instFiniteResField`, `exists_dvd_sub_algebraMap`, `v_inv` ...
- **Live Definitions (5):** `idem`, `instAlgebraRingOfIntegersSubtype𝔸fMemSubringÔ`, `instStarRingSubtype𝔸fMemSubringÔ`, `match_1_1`, `instStarRing𝔸f`

### `Lib.Adelic.Adeles.AdeleSelfDual`
- **Depends on (1):** `Lib.Adelic.Adeles.AdditiveCharBasic`
- **Live Theorems (4):** `ψf_half`, `isDualFamily_ratAdeles`, `isDualFamily_ratMatrices`, `stdAddChar_half`
- **Live Definitions (0):** _none_

### `Lib.Adelic.Adeles.AdelicModulus`
- **Depends on (5):** `Lib.Adelic.Adeles.RationalPoints`, `Lib.Adelic.Unitary.SpaceGram`, `Lib.ClassField.HeckeL.EulerProduct`, `Lib.General.Algebra.GeneralisedIndex`, `Lib.Weil.DualPair.Kronecker`
- **Live Theorems (23):** `ideleAbs_eq_one_of_mem_unitary`, `finIdeleAbs_locIdele`, `volume_map_mul_mul_adele`, `exists_sq_eq_q_of_inert`, `instIsStarStable𝔸fÔ`, `det_star`, `isValuationPair_Ohat`, `eq_one_of_orbits`, `finIdeleAbs_principalIdele`, `ideleAbs_pos`, `ideleAbs_eq_prod_of_v_eq_one`, `isSplit_of_q_prime` ...
- **Live Definitions (4):** `match_1_1`, `match_1_3`, `finIdeleAbs`, `ideleAbs`

### `Lib.Adelic.Adeles.CoprimeValuation`
- **Depends on (1):** `Lib.General.LinearAlgebra.Base`
- **Live Theorems (43):** `q_bounds`, `continuous_adeleMap`, `toNumberField`, `singleAdele_of_ne`, `mem_star_place`, `map_star_CM`, `isEquiv_comap_locMap`, `eq_1`, `valuation_star`, `instIsLocalRingSubtypeAdicCompletionRingOfIntegersMemValuationSubringLocInt`, `adeleMap_apply`, `exists_primitive_root` ...
- **Live Definitions (37):** `PlaceEmbedding`, `Ô`, `below`, `CMType`, `match_1_1`, `reduceAt`, `instFieldResField`, `IsSplit`, `q`, `𝔸f`, `instMeasurableSpaceLocField`, `toPlaceEmbedding` ...

### `Lib.Adelic.Adeles.ExtensionByZero`
- **Depends on (2):** `Lib.General.NumberTheory.LocalProduct`, `Lib.Weil.MixedModel.AdelicSum`
- **Live Theorems (5):** `adeleOfLocal_evalPlaces`, `evalPlaces_adeleOfLocal`, `continuous_adeleOfLocal`, `continuous_evalPlaces`, `evalPlaces_apply`
- **Live Definitions (2):** `evalPlaces`, `adeleOfLocal`

### `Lib.Adelic.Adeles.FinitePlaceDensity`
- **Depends on (3):** `Lib.Adelic.Adeles.ExtensionByZero`, `Lib.DiscreteSeries.Bruhat.BigCell`, `Lib.SiegelWeil.Mass.TorusMajorant`
- **Live Theorems (41):** `exists_eichler_orbitPoint_eq`, `locProd_O_eq_map_evalPlaces`, `quadricMeasure_cone_le`, `md_det_eq_one`, `instContinuousStarLocProd`, `star_evalPlaces`, `data_mem`, `instIsOpenUnitsLocProd`, `skewMeasure_setOf_mul_mem`, `adeleOfLocal_star`, `intVectors_open_compact_vol`, `adeleOfLocal_evalPlaces_mul` ...
- **Live Definitions (19):** `match_1_1`, `toPlace`, `match_1_3`, `match_1_1`, `match_1_3`, `match_1_1`, `R`, `intUnits`, `contentIndex`, `ratIntegralOff`, `match_1_3`, `IntegralPlace` ...

### `Lib.Adelic.Adeles.IdeleHilbert90`
- **Depends on (1):** `Lib.GaloisRep.Hilbert90.TameDescent`
- **Live Theorems (19):** `comap_surjective`, `exists_ideal_pow_eq_span_singleton`, `eq_1`, `mem_comap`, `isHomeomorph_adeleCombination`, `hilbert90_finite_idele`, `adeleMap_mem_Ohat`, `adeleMap_star`, `exists_pow_eq_span_inv_lt`, `mem_range_finAdeleIncl_iff`, `adeleCombination_repr`, `letterMinor_ne_zero` ...
- **Live Definitions (14):** `letterMinor`, `adeleAlgebra`, `match_1_4`, `trivialHecke`, `match_1_3`, `match_1_5`, `match_1_1`, `adeleBasis`, `match_1_3`, `heckePolyCoeff`, `match_1_1`, `match_1_1` ...

### `Lib.Adelic.Adeles.LocalComponents`
- **Depends on (1):** `Lib.Adelic.Unitary.SpaceDefs`
- **Live Theorems (51):** `mem_of_Kf_le_of_supportedOn_le`, `hcongr_2`, `map_evalAt_cutGL`, `componentOn_mem_Kf`, `mem_supportedOn`, `congr_simp`, `star_idem_conjClosure`, `atSplits_mem_supportedOn`, `supportedOn_compl`, `hcongr_2`, `mem_intGL_Ô`, `atSplit_mem_Kf` ...
- **Live Definitions (5):** `atSplits`, `conjClosure`, `match_1_1`, `componentOn`, `IsConjDisjoint`

### `Lib.Adelic.Adeles.MatrixApprox`
- **Depends on (2):** `Lib.Adelic.Adeles.AdeleSelfDual`, `Lib.Adelic.Adeles.IdeleHilbert90`
- **Live Theorems (3):** `instInfiniteFinPlace`, `denseRange_Φ`, `denseRange_rat_matrix_add`
- **Live Definitions (2):** `match_1_1`, `idemAdele`

### `Lib.Adelic.Adeles.NormAbsValue`
- **Depends on (2):** `Lib.Adelic.Adeles.AdelicModulus`, `Lib.ClassField.Places.AdeleNorm`
- **Live Theorems (3):** `norm_localNorm`, `v_localNorm`, `finIdeleAbs_adeleNorm`
- **Live Definitions (1):** `match_1_1`

### `Lib.Adelic.Adeles.OneSidedPoisson`
- **Depends on (1):** `Lib.Adelic.Adeles.AdeleSelfDual`
- **Live Theorems (1):** `sum_le_of_fourier`
- **Live Definitions (0):** _none_

### `Lib.Adelic.Adeles.RationalPoints`
- **Depends on (2):** `Lib.Adelic.Unitary.SpaceDefs`, `Lib.General.Analysis.FundamentalDomain`
- **Live Theorems (37):** `instNontrivial𝔸f`, `instDiscreteTopologySubtypeGMemSubgroupMapGeneralLinearGroupUJRatEmbed`, `isCovolOneLattice_ratAdeles`, `toDiscreteTopology`, `exists_mixedEquiv`, `norm_maximalRealSubfield_eq_mul_star`, `exists_hasFundDomain_toAdele`, `eq_1`, `isCovolOneLattice_ratVectors`, `trace_maximalReal_eq_add_star`, `volÔ_eq`, `instLatMatrix𝔸RatM` ...
- **Live Definitions (11):** `match_1_1`, `ratVectors`, `xFin`, `ratMatrices`, `IsCovolOneLattice`, `ratAdeles`, `match_1_3`, `HasFundDomain`, `match_1_5`, `match_1_1`, `match_1_1`

### `Lib.Adelic.Cartan.ProjectiveModules`
- **Depends on (1):** `Lib.ClassField.GaloisCohomology.DiscreteUnits`
- **Live Theorems (6):** `eq_one_of_isHigmanProjective`, `isHigmanProjective_of_coprime`, `exists_open_sylow`, `devissage_induction`, `of_isShortExact`, `exists_permModule_isHigmanProjective`
- **Live Definitions (13):** `match_1_3`, `match_1_3`, `match_1_1`, `FiniteKilledFixedInj`, `TrivialOn`, `IsHigmanProjective`, `match_1_5`, `match_1_1`, `match_1_3`, `match_1_1`, `match_1_11`, `match_1_1` ...

### `Lib.Adelic.CuspForms.AlgebraicForms`
- **Depends on (2):** `Lib.Adelic.CuspForms.WeightParameter`, `Lib.Weil.Unramified.SphericalHecke`
- **Live Theorems (11):** `isForm_ofAlgForm`, `star_ofAlgForm`, `algFormCoeff_algFormRep`, `isAutomorphic_algFormCoeff`, `integral_eq_classIntegral_of_isLevel`, `ofAlgForm_toAlgForm`, `isStd_signedSpace`, `isSphericalWith_toAlgForm_iff`, `eval_heckePoly`, `integral_mul_eq_classIntegral`, `toAlgForm_formRep`
- **Live Definitions (5):** `algFormEquiv`, `toAlgForm`, `match_1`, `match_3`, `match_1_1`

### `Lib.Adelic.CuspForms.BaseLevel`
- **Depends on (1):** `Lib.GaloisRep.Main.SphericalAllRanks`
- **Live Theorems (18):** `apart`, `exists_level`, `heckeFun_mem_localGroupAlgebra`, `localGroupAlgebra_le_endPreserving`, `attached_galRep`, `commute_of_mem_localGroupAlgebra`, `map_mem`, `dvd_q_sub_one`, `mem_iff_eventually`, `repOff_eq_of_mem_trivialOn`, `iSupIndep_val`, `formsOfLevel_base_le` ...
- **Live Definitions (29):** `instAlgebraEllAdicIntegersComplex`, `instCommRingEllAdicIntegers`, `match_1_1`, `galRep`, `frobData`, `BaseLevel`, `FormEnd`, `instAlgebraEllAdicIntegersPadicAlgCl`, `Y`, `instAlgebraEllAdicIntegersFormEnd`, `repOff`, `EllAdicIntegers` ...

### `Lib.Adelic.CuspForms.ClassReps`
- **Depends on (2):** `Lib.Adelic.Landherr.WeakApprox`, `Lib.GLn.SchurModule.WeightRepBasic`
- **Live Theorems (17):** `eq_1`, `Kf_le_localLevel`, `weylGauge_le_one_of_integralAbove`, `weylGauge_smul`, `exists_mul_mem_integralAbove`, `weylGauge_le_one_iff`, `weylGauge_mul`, `weylGauge_deltaForm_le`, `weylGauge_embFin`, `eq_1`, `adeleExtension_mem_intGL`, `sqrt_weylNormSq_sum_le` ...
- **Live Definitions (5):** `embValRing`, `GaugeLe`, `integralFormsAt`, `instFintypeStdClasses`, `StdClasses`

### `Lib.Adelic.CuspForms.CuspStep`
- **Depends on (2):** `Lib.Adelic.CuspForms.Petersson`, `Lib.Weil.MixedModel.AdaptedSplitting`
- **Live Theorems (6):** `star`, `one_le_cuspConst`, `norm_le_of_firstMinimum_lt`, `eq_1`, `nsmul`, `eq_1`
- **Live Definitions (9):** `IsIntBounded`, `match_1_1`, `match_1_21`, `match_1_28`, `match_1_26`, `cuspConst`, `match_1_8`, `match_1_33`, `match_1_10`

### `Lib.Adelic.CuspForms.DeltaForms`
- **Depends on (2):** `Lib.Adelic.Hecke.ClassMean`, `Lib.GLn.Branching.BranchingVector`
- **Live Theorems (10):** `levelSpace_smoothFormRep_apply`, `mem_smoothFunctions_of_eigen`, `classSum_deltaForm`, `finite_levelSpace_smoothFormRep`, `instFactEventuallyEqSubtypeMemSubgroupComplexNhdsOfNatCoeMonoidHomForall_lib`, `schur_conjTranspose_weylGram_schur`, `finrank_levelSpace_smoothFormRep`, `eq_of_eq_on_class_reps`, `weylNormSq_schur_le`, `smoothFormRep_apply_apply_coe`
- **Live Definitions (5):** `SmoothForm`, `deltaForm`, `match_1_1`, `freeLevelEquiv`, `smoothFormRep`

### `Lib.Adelic.CuspForms.Petersson`
- **Depends on (1):** `Lib.Adelic.CuspForms.RealConvolution`
- **Live Theorems (11):** `norm_le_dist`, `petersson_real_translate`, `conj`, `petersson_realConv_realConv`, `integral_comp_mul_right`, `realConv_translate`, `inner_eq_petersson`, `conj_petersson`, `exists_rat_norm_le_height`, `exists_norm_le_of_isCompact`, `inner_formRep`
- **Live Definitions (3):** `match_1_6`, `match_1_2`, `match_1_4`

### `Lib.Adelic.CuspForms.RealConvolution`
- **Depends on (3):** `Lib.Adelic.Reduction.Defs`, `Lib.Adelic.Transference.MassBasic`, `Lib.DiscreteSeries.Rigidity.KernelFixes`
- **Live Theorems (30):** `comp_mul_right`, `exists_bump`, `mem_levelSpace_formRep_iff`, `integrable_moment`, `toIsIdempotentKernel`, `le_prod_opNorm`, `formRep_apply`, `instIsMulCommutativeGfUnit`, `isRapid_of_isCocompact`, `isAutomorphic_realConv`, `bounded`, `instIsMulRightInvariantGVolume` ...
- **Live Definitions (9):** `match_1_1`, `match_1_3`, `bumpProduct`, `rapidFunctions`, `IsCuspKernel`, `match_1`, `match_1_1`, `match_1_1`, `match_1_1`

### `Lib.Adelic.CuspForms.ReproducingKernel`
- **Depends on (1):** `Lib.Adelic.CuspForms.CuspStep`
- **Live Theorems (6):** `finite_levelSpace`, `exists_form_eq_tsum`, `exists_norm_mul_height_pow_le`, `isForm_realConv`, `mem_rapidFunctions`, `exists_kernel_form`
- **Live Definitions (8):** `match_1_6`, `match_1_1`, `match_1_1`, `match_1_8`, `match_1_1`, `match_1_1`, `match_1_3`, `match_1_3`

### `Lib.Adelic.CuspForms.SmoothFormPairing`
- **Depends on (3):** `Lib.Adelic.CuspForms.RealConvolution`, `Lib.GLn.SchurModule.WeightRepBasic`, `Lib.Weil.Unramified.SphericalHecke`
- **Live Theorems (6):** `smoothPairing_formTranslation`, `block_embFin`, `pairing_mem_smoothInvariants`, `sub_one_mem_span_iff_atPlace`, `inf_supportedOn_le_principalLevel`, `formTranslation_apply_apply_coe`
- **Live Definitions (5):** `forms`, `smoothPairing`, `match_1_1`, `formTranslation`, `match_1_1`

### `Lib.Adelic.CuspForms.WeightParameter`
- **Depends on (2):** `Lib.Adelic.CuspForms.Petersson`, `Lib.GLn.SchurModule.SchurOrthogonality`
- **Live Theorems (12):** `hasGap`, `prod_formalDegree`, `hcParameter_strictAnti`, `exists_decrPosition_eq`, `isHCParam_hcParameter`, `highestVector_cyclic`, `eq_1`, `lowestKType_eq`, `hcParameter_eq_of_steps`, `gramForm_conjWeylRep_eq_dsCoeff`, `eq_hcParameter`, `eq_1`
- **Live Definitions (1):** `match_1_1`

### `Lib.Adelic.Hecke.ClassMean`
- **Depends on (1):** `Lib.General.Measure.SubgroupIntegral`
- **Live Theorems (24):** `finite_aut`, `classIntegral_add`, `classSum_one_of_le`, `apply_doubleCoset_out`, `classSum_pos`, `surjective_doubleCoset_mk_mul`, `classSum_eq_relIndex_smul`, `classIntegral_mem_nsmul`, `card_classes_eq_classSum`, `classIntegral_eq_of_le`, `of_le`, `classIntegral_eq_classSum` ...
- **Live Definitions (6):** `smoothInvariants`, `match_1_1`, `HasFiniteType`, `rightStab`, `smoothFunctions`, `classIntegral`

### `Lib.Adelic.Hecke.ClassSumBounds`
- **Depends on (6):** `Lib.CM.FormalGroup.FormalHeight`, `Lib.ClassField.HeckeCharacter.LevelModulus`, `Lib.Cohomology.Etale.TestRings`, `Lib.LocalGL.Green.LabelIdempotents`, `Lib.SiegelWeil.Formula.ZeroTermHeight`, `Lib.Weil.Construction.FockThetaFunctions`
- **Live Theorems (2):** `sqrt_weylNormSq_classSum_le`, `weylGauge_classSum_le_one`
- **Live Definitions (0):** _none_

### `Lib.Adelic.Landherr.Landherr`
- **Depends on (1):** `Lib.ClassField.Global.CMNorms`
- **Live Theorems (5):** `exists_eq_move`, `exists_form_eq_one`, `exists_sq_add_sq_quadraticAlgebra`, `exists_rat_frame_of_adelic`, `landherr`
- **Live Definitions (6):** `match_1_1`, `match_1_17`, `match_1_3`, `match_1_7`, `match_1_1`, `match_1_9`

### `Lib.Adelic.Landherr.WeakApprox`
- **Depends on (2):** `Lib.Adelic.Adeles.MatrixApprox`, `Lib.Adelic.Unitary.SpaceBasic`
- **Live Theorems (3):** `instInfiniteSubtypeMemSubmonoidUnitary`, `eventually_tendsto_cayleyMap`, `weak_approximation`
- **Live Definitions (1):** `cayleyMap`

### `Lib.Adelic.QuotientMeasure.PeriodicMean`
- **Depends on (2):** `Lib.DiscreteSeries.CuspKernel.CircleMean`, `Lib.Weil.Construction.SubmoduleNormedSpace`
- **Live Theorems (14):** `continuous_out`, `integrable_out`, `eq_1`, `quotMean_const`, `quotMean_translate`, `instBorelSpaceQuotientAddSubgroup_lib`, `quotMean_comp`, `instIsProbabilityMeasureQuotientAddSubgroupAddHaarMeasureTopPositiveCompacts_lib`, `quotMean_quotMean`, `norm_quotMean_le`, `congr_simp`, `apply_out_mk` ...
- **Live Definitions (3):** `quotMean`, `quotMeasurableSpace`, `IsContPeriodic`

### `Lib.Adelic.QuotientMeasure.Unimodular`
- **Depends on (2):** `Lib.DiscreteSeries.CuspKernel.CircleMean`, `Lib.General.Measure.SubgroupIntegral`
- **Live Theorems (50):** `measurePreserving_orbitMeasure`, `tsum_le_of_separated`, `isFiniteMeasure_addOrbitMeasure`, `addCutoff`, `measurePreserving_addOrbitMeasure`, `instNeZeroMeasureQms`, `identDistrib_orbitMeasure`, `weak_transference_covering_radius`, `identDistrib_addOrbitMeasure_comp`, `ae_lt_top`, `measurePreserving`, `measurePreserving` ...
- **Live Definitions (14):** `match_1_1`, `match_1_1`, `match_1`, `match_1_1`, `match_1_1`, `match_1_1`, `match_1_1`, `match_1_1`, `match_1_1`, `match_1_2`, `match_1`, `match_1_1` ...

### `Lib.Adelic.Reduction.Defs`
- **Depends on (2):** `Lib.Adelic.Reduction.MahlerForms`, `Lib.DiscreteSeries.FlenstedJensen.RepresentationDefs`
- **Live Theorems (27):** `instMeasurableMul₂G`, `conj`, `rat_mul`, `map₂`, `realConv_eq`, `comp_mul_right`, `instSFiniteGVolume`, `instIsHaarMeasureGVolume`, `bounded`, `toIsAutomorphic`, `eq_1`, `lintegral_encard_ne_top` ...
- **Live Definitions (29):** `ω`, `casesOn`, `match_1_1`, `petersson`, `quotMeasure`, `peterssonCore`, `formRep`, `match_1_3`, `match_1_7`, `match_1_5`, `IsForm`, `match_1_5` ...

### `Lib.Adelic.Reduction.FirstMinimum`
- **Depends on (1):** `Lib.Adelic.Unitary.SpaceBasic`
- **Live Theorems (13):** `mem_and_norm_le_of_vecAtPoint`, `firstMinimum_pos`, `eq_zero_of_isotropic_of_definite`, `firstMinimum_le`, `exists_smul_mem_baseLattice`, `stdForm_dotProduct_fst`, `firstMinimum_le_one`, `eq_zero_of_vecAtPoint_fst`, `form_eq_zero_of_norm_mul_lt_one`, `le_firstMinimum_iff`, `one_le_firstMinimum`, `move_vecAtPoint` ...
- **Live Definitions (2):** `match_1_3`, `match_1_1`

### `Lib.Adelic.Reduction.MahlerForms`
- **Depends on (1):** `Lib.Adelic.Unitary.SpaceBasic`
- **Live Theorems (5):** `exists_compact_gram_entry`, `exists_eq_zero_of_zpow_mul_mem`, `isCompact_setOf_le_ideleAbs_det`, `exists_isCompact_profileBases`, `exists_finite_gram`
- **Live Definitions (6):** `match_1_1`, `match_1_1`, `match_1_3`, `match_1_1`, `match_1_3`, `match_1_1`

### `Lib.Adelic.Transference.MassBasic`
- **Depends on (3):** `Lib.Adelic.Adeles.AdditiveCharBasic`, `Lib.Adelic.Reduction.FirstMinimum`, `Lib.Adelic.Reduction.MahlerForms`
- **Live Theorems (17):** `exists_short_basis_matrix`, `classSum_card_norm_one_eq_mass`, `exists_rat_near_of_mem_differentIdeal`, `eq_1`, `mahler_criterion`, `exists_isCompact_of_bounded_frame`, `mem_stdRatPoints_iff`, `exists_short_basis`, `exists_isCompact_finitePart`, `classSum_stdRatPoints_eq_mass`, `exists_short_basis_stdSpace`, `exists_isCompact_of_definite` ...
- **Live Definitions (13):** `match_1_12`, `match_1_2`, `match_1`, `match_1_10`, `match_1_1`, `match_1_1`, `match_1_1`, `match_1_3`, `match_3`, `match_1_9`, `match_1_8`, `match_1_6` ...

### `Lib.Adelic.Unitary.CongruenceLevel`
- **Depends on (3):** `Lib.Adelic.Adeles.LocalComponents`, `Lib.Adelic.Hecke.ClassMean`, `Lib.General.LinearAlgebra.ColumnLattices`
- **Live Theorems (70):** `transvectionGL_mem_proIwahori`, `instHasFiniteTypeBotSubgroupTopOfCompactSpace`, `adjoint_eq_inv`, `mem_proIwahori`, `residue_eq_one_iff_lt`, `eventually_fixed`, `card_GL_le`, `dvd_iff_Ô`, `char_eventually_eq_one`, `eq_1`, `relIndex_levelOf`, `isOpen_congruenceGL_span` ...
- **Live Definitions (30):** `residuePreimage`, `torusChar`, `IsIwahoriEigen`, `reduceFamily`, `reduceGL`, `blockParahoric`, `principalLevel`, `match_1_3`, `iwahoriHeckeHom`, `permGL`, `normAbsChar`, `IsExponent` ...

### `Lib.Adelic.Unitary.SpaceBasic`
- **Depends on (2):** `Lib.Adelic.Witt.SpaceOperations`, `Lib.GaloisRep.BaseChange.OrbitClassSum`
- **Live Theorems (37):** `continuous_iff`, `ext_mat`, `vecAtPoint_injective`, `isClosedEmbedding_mat`, `ideleAbs_det_mkAdelicGL`, `congr_simp`, `eq_zero_of_norm_Φ`, `ext`, `sum_mem_Γ`, `witt`, `eq_1`, `stdForm_vecAtPoint` ...
- **Live Definitions (11):** `profileBases`, `twoAtInfinity`, `firstMinimum`, `IsModerate`, `archCoords`, `height`, `dilationGroup`, `match_1_1`, `dyadicDiag`, `latticeBall`, `IsRapid`

### `Lib.Adelic.Unitary.SpaceDefs`
- **Depends on (3):** `Lib.Adelic.Adeles.AdditiveCharDefs`, `Lib.General.LinearAlgebra.ValuedMatrix`, `Lib.General.Measure.SubgroupIntegral`
- **Live Theorems (47):** `inj`, `val_ext`, `volume_Kf`, `instLocallyCompactSpaceGf`, `isCompact`, `instBorelSpaceGf`, `le`, `evalInf_apply`, `isOpen_Kf`, `mat_one`, `instSecondCountableTopologyGf`, `isOpen_congruenceGL` ...
- **Live Definitions (46):** `stdSpace`, `casesOn`, `noConfusion`, `vecAtPoint`, `embFin`, `Γ`, `Space`, `x`, `noConfusion`, `GInf`, `baseLattice`, `HasLevel` ...

### `Lib.Adelic.Unitary.SpaceGram`
- **Depends on (2):** `Lib.Adelic.Unitary.SpaceDefs`, `Lib.Weil.GaussSum.LocalHomUnit`
- **Live Theorems (11):** `map_J_inv`, `stdForm_one`, `map_J`, `conjTranspose_map_toAdele`, `stdForm_mul_self`, `isUnit_stdForm`, `stdForm_conjTranspose`, `conjTranspose_J`, `isHermitian_J`, `isUnit_J`, `map_J_inv_mul_map_J`
- **Live Definitions (0):** _none_

### `Lib.Adelic.Witt.FrameAction`
- **Depends on (1):** `Lib.General.LinearAlgebra.ColumnLattices`
- **Live Theorems (29):** `besselFrame_last`, `besselFrame_injective`, `star_form`, `of_isUnit_gram`, `mem_besselU0_iff`, `witt`, `isValuationPair_top`, `eq_1`, `eq_1`, `mulVec_injective`, `congr_simp`, `submatrix_mul_besselFrame` ...
- **Live Definitions (9):** `HasLeftInv`, `match_1_1`, `colSpan`, `match_1_1`, `match_1_1`, `quasiReflection`, `match_1_1`, `IsPrimitiveMatrix`, `match_1_3`

### `Lib.Adelic.Witt.SpaceOperations`
- **Depends on (3):** `Lib.Adelic.Adeles.AdelicModulus`, `Lib.DiscreteSeries.Bruhat.EichlerMaps`, `Lib.GaloisRep.Hilbert90.UnitaryHilbert90`
- **Live Theorems (22):** `exists_orthonormal_Ô`, `signMatrix_neg`, `reindex_J`, `exists_orthonormal_mul`, `sum_J`, `witt_Ohat_of_orthonormal`, `exists_norm_eq_Ô`, `mat_neg`, `exists_map_subtype_eq`, `val_reindexGL_apply`, `move_J`, `gram_mkAdelicGL` ...
- **Live Definitions (24):** `match_1_3`, `sum`, `normNegOneIdele`, `match_1_1`, `match_1_10`, `blockGL`, `match_1_1`, `match_1_1`, `reindexGL`, `move`, `neg`, `sum` ...

## Lib.Analytic

### `Lib.Analytic.Landau.PolarLandau`
- **Depends on (1):** `Lib.General.NumberTheory.QuadFieldSplitting`
- **Live Theorems (13):** `tendsto_sub_mul_logDeriv_entireL`, `quadTwist_apply`, `landau`, `congr_simp`, `LSeriesHasSum_mul_vonMangoldt`, `entireL_ne_zero`, `eq_1`, `laplace_pow`, `summable_taylor_of_removable`, `analyticAt_entireL`, `integrableOn_laplace_of_abs_le`, `eq_1` ...
- **Live Definitions (2):** `match_1_1`, `IsPolar`

### `Lib.Analytic.QuadraticTwist.ZeroFreeTwist`
- **Depends on (2):** `Lib.Analytic.Landau.PolarLandau`, `Lib.General.NumberTheory.ZeroSymmetry`
- **Live Theorems (31):** `summable_and_norm_gaussianTheta_le`, `thetaTailIntegral_zero_le_two_mul`, `gaussianMellin_eq`, `norm_sum_jacobiSym_le`, `exists_entireL_quadTwist_ne_zero`, `poisson_summation_gaussianMonomial`, `mellin_gaussianTheta_char`, `fun_cases_unfolding`, `gaussianTheta_poisson_summation`, `norm_mul_moebius_le_one`, `sum_sq_gaussianTheta_jacobiSym_le`, `eventually_mul_norm_deriv_entireL_lt` ...
- **Live Definitions (18):** `match_1_1`, `gaussianTheta`, `gaussianMellin`, `gaussianMonomial`, `match_1_1`, `match_1_4`, `match_1_28`, `match_1_9`, `match_1_3`, `thetaTailIntegral`, `match_1_2`, `match_1_12` ...

## Lib.CM

### `Lib.CM.FormalGroup.FormalHeight`
- **Depends on (3):** `Lib.Analytic.Landau.PolarLandau`, `Lib.CM.LocalHeight.EulerAdditionFormula`, `Lib.GaloisRep.Main.LocalEmbedding`
- **Live Theorems (15):** `conj_isogeny_mem_lattice`, `eq_1`, `exists_unit_coeff_degree_le`, `isAlgebraic_of_padic`, `complex_multiplication_theta`, `eq_d_of_span_eq_sq`, `hasSum_ideal_classes`, `thetaQuotient_eq_one`, `classGroup_sq_bijective`, `eulerProd_one_eq_zeta_mul`, `exists_taylorVia_twistedTranslate_theta`, `map_eq_self_of_mem_quadInt` ...
- **Live Definitions (13):** `match_1_1`, `match_1_4`, `match_1_4`, `match_1_36`, `match_1_1`, `match_1_10`, `match_1_6`, `galConjugate`, `match_1_4`, `match_1_3`, `match_1_3`, `match_1_2` ...

### `Lib.CM.LocalHeight.EulerAdditionFormula`
- **Depends on (2):** `Lib.CM.LocalHeight.IsogenyIntegrality`, `Lib.ClassField.Places.UnramifiedCharacters`
- **Live Theorems (10):** `translatedWpDeriv_add_mem_multiPhiRing`, `eq_def`, `kronecker_limit`, `mem_normPairClosure_of_pow_eq`, `subst_mem_multiPhiRing`, `map_sqrt_neg_sq`, `sqrt_neg_mem_quadInt`, `exists_log_theta`, `exists_map_eq_and_map_star_eq_pow`, `instCharPResidueFieldSubtypePadicComplexMemSubringValRingCp`
- **Live Definitions (5):** `match_1_1`, `match_1_1`, `match_1_1`, `multiPhiRing`, `normPairClosure`

### `Lib.CM.LocalHeight.IsogenyIntegrality`
- **Depends on (2):** `Lib.General.Algebra.AdicRingHomExt`, `Lib.General.Algebra.JetChainRule`
- **Live Theorems (48):** `exists_subst_inverse`, `taylorVia_curve_eq`, `norm_natCast_eq_inv_pow_padicValNat`, `congruencePart_eq_sum`, `eq_sum_pow_of_sub_pow_eq`, `smul_mem`, `rescale_smul`, `taylorAtZero_monomialSection`, `norm_a₁_le_one`, `constantCoeff_subst_eq`, `rescale_translatedWpDeriv_mem`, `constantCoeff_taylorVia` ...
- **Live Definitions (17):** `match_1_3`, `match_1_1`, `match_1_1`, `match_1_19`, `thetaQuotient`, `match_1_15`, `match_1_3`, `congruencePart`, `match_1_1`, `phiSeriesRing`, `IsSeriesGenerator`, `expSubst` ...

### `Lib.CM.Reciprocity.SemilinearWeilLaw`
- **Depends on (1):** `Lib.Weil.Lift.Staircase`
- **Live Theorems (4):** `multiplierRatio_sq`, `semilinear_intertwines_weil`, `eq_1`, `map_finMultiplier_mul_conj`
- **Live Definitions (1):** `multiplierRatio`

### `Lib.CM.Sigma.PadicSeriesDefs`
- **Depends on (3):** `Lib.CM.Sigma.SigmaFunction`, `Lib.General.NumberTheory.QuadFieldSplitting`, `Lib.Shimura.ComplexTheta.CanonicalMultiplier`
- **Live Theorems (136):** `eq_2`, `quadGen_mem_quadInt`, `monomialSection_eq`, `eq_1`, `eq_1`, `eq_1`, `taylorAtZero_comp_mul`, `a₁_sq`, `eq_1`, `t_notMem`, `eq_1`, `weierstrass_disc_ne_zero` ...
- **Live Definitions (34):** `latticeModule`, `valRingCp`, `taylorAtZero`, `translatedWp`, `a₁`, `translatedWpDeriv`, `match_1_4`, `match_1_1`, `CMLattice`, `noConfusionType`, `quadGen`, `match_1_1` ...

### `Lib.CM.Sigma.SigmaFunction`
- **Depends on (2):** `Lib.General.LinearAlgebra.HuaIntegral`, `Lib.Shimura.ComplexTheta.ThetaDimension`
- **Live Theorems (26):** `area_pos`, `eq_zero_of_entire_mul_eq_zero`, `sigma_apply_zero`, `sigma_mem_thetaSpace`, `differentiable_sigma`, `eq_1`, `instIsPosRiemannComplexHermitianForm`, `thetaSpace_two_eq_span`, `exists_isIsogeny_of_mul_mem_lattice`, `sigma_eq_zero_iff`, `sigma_neg`, `finrank_thetaSpace_nsmul` ...
- **Live Definitions (10):** `hermitianForm`, `IsIsogeny`, `match_1_1`, `match_1_3`, `sigmaSign`, `σ`, `match_1_1`, `match_1_1`, `match_1_1`, `area`

## Lib.ClassField

### `Lib.ClassField.Chebotarev.FrobeniusFilter`
- **Depends on (2):** `Lib.ClassField.Global.NormTheorems`, `Lib.GaloisRep.Pseudocharacter.FibreSum`
- **Live Theorems (10):** `dense_of_mostFrobenii`, `tendsto_mostFrobeniiAt`, `isFrob`, `chebotarev`, `hcongr_9`, `eventually_mostFrobenii`, `isPlaceOver`, `prime_q`, `mostFrobenii_push`, `instNeBotFrobeniusDatumMostFrobeniiAt`
- **Live Definitions (12):** `match_1_6`, `mostFrobenii`, `frob`, `w`, `match_1_1`, `casesOn`, `valRing`, `match_1_1`, `mostFrobeniiAt`, `FrobeniusDatum`, `match_1_3`, `match_1_1`

### `Lib.ClassField.GaloisCohomology.CupProduct`
- **Depends on (1):** `Lib.ClassField.GaloisCohomology.DiscreteUnits`
- **Live Theorems (5):** `eq_1`, `instFiniteAddMonoidHomDiscreteUnits`, `cupProduct_flip`, `card_pairingAnnihilator_mul_card`, `instDiscreteTopologyAddMonoidHom_lib`
- **Live Definitions (9):** `cartierDual`, `instTopologicalSpaceAddMonoidHom_lib`, `match_1_1`, `evalCup`, `pairingAnnihilator`, `unitsModule`, `cupProduct`, `cartierDualMap`, `instDivisibleByDiscreteUnitsInt`

### `Lib.ClassField.GaloisCohomology.CyclicClass`
- **Depends on (1):** `Lib.General.LinearAlgebra.Base`
- **Live Theorems (34):** `mul_iff`, `instDiscreteTopologyDiscreteUnits`, `mem_decompGroup`, `inv_mul`, `toIsTopologicalGroup`, `val_smul_lt_one`, `cast_carry`, `conj`, `instCharZeroΩ`, `toIsGalois`, `conj_mem_decompGroup_smul`, `toCharZero` ...
- **Live Definitions (42):** `Ω`, `QZChar`, `pairMapH2`, `cycCharIn`, `charRep`, `IsPlaceOver`, `carry`, `match_1`, `match_1`, `instAddCommGroupQZ`, `casesOn`, `decompGroup` ...

### `Lib.ClassField.GaloisCohomology.CyclicNorm`
- **Depends on (2):** `Lib.ClassField.GaloisCohomology.SylowReduction`, `Lib.ClassField.GreenbergWiles.ExtendCharacter`
- **Live Theorems (7):** `corestrictH0_ofBase_eq_norm`, `eq_1`, `cokerKerIndex_local_units`, `cyclicClass_eq_zero_iff_norm`, `of_fixingSubgroup_eq`, `tate_index_formula_norm`, `cyclicClass_spec`
- **Live Definitions (5):** `match_1_3`, `match_1_3`, `match_1_1`, `match_1_1`, `match_1_1`

### `Lib.ClassField.GaloisCohomology.DiscreteUnits`
- **Depends on (2):** `Lib.ClassField.Places.ProfiniteGalois`, `Lib.General.Groups.RatModInt`
- **Live Theorems (17):** `restrictAlong`, `card_eq_mul`, `ext`, `card_eq_mul_of_exact`, `eq_1`, `exists_mem_of_orbit_reps`, `continuous`, `exists_nsmul`, `snd_mem_Z1`, `card_eq_card_comap_mul_card_map`, `card_le_of_isShortExact`, `discrete` ...
- **Live Definitions (25):** `trivialisedCocycles`, `sum`, `submodule`, `HasFewCocycles`, `funModule`, `addCommGroup`, `topologicalSpace`, `moduleR`, `ofNeZero`, `IsShortExact`, `const`, `restrictAlong` ...

### `Lib.ClassField.GaloisCohomology.SylowReduction`
- **Depends on (2):** `Lib.ClassField.GaloisCohomology.CupProduct`, `Lib.ClassField.Places.UnramifiedCharacters`
- **Live Theorems (18):** `index_smul_eq_sum_const`, `resH2_cyclicClass_eq_zero`, `funModule_apply_one`, `exists_kummer_cocycle`, `hilbert90_unitsRep`, `exists_ker_eq_of_isCyclic`, `congr_simp`, `shapiroH2_injective`, `index_smul_eq_zero_of_resH2`, `mapH2_sum_eq_index_smul`, `shapiro_H1`, `exists_coset_section` ...
- **Live Definitions (10):** `corestrictH0`, `comap`, `HoldsCorestrictions`, `match_1_1`, `match_1_3`, `match_1_2`, `match_1_3`, `match_1_1`, `shapiroH2`, `shapiroZ1`

### `Lib.ClassField.GaloisCohomology.TameCocycles`
- **Depends on (1):** `Lib.ClassField.GreenbergWiles.SelmerMembership`
- **Live Theorems (5):** `length_localCocycles_le`, `cocycle_apply_inv`, `tame_affineAction`, `exists_conj_side_detects`, `congr_simp`
- **Live Definitions (6):** `match_1_5`, `match_1_1`, `affineAction`, `match_1_7`, `match_1_3`, `localCocycles`

### `Lib.ClassField.Global.Avatars`
- **Depends on (1):** `Lib.ClassField.Chebotarev.FrobeniusFilter`
- **Live Theorems (15):** `index_pow_local_le`, `exists_kummer_chars`, `index_range_pow_eq`, `smul_root_eq_of_local_pow`, `sum_ord_smul_frob_eq_zero`, `eq_1`, `exists_detecting_points_hom`, `continuous_avatar`, `exists_avatar`, `index_pow_at_places_le`, `adeleNorm_adeleNorm`, `eq_zero_of_unramified_off` ...
- **Live Definitions (7):** `match_1_1`, `match_1_4`, `avatar`, `match_1_1`, `idelesPowAt`, `match_1_1`, `match_1_2`

### `Lib.ClassField.Global.CMNorms`
- **Depends on (3):** `Lib.Adelic.Reduction.FirstMinimum`, `Lib.ClassField.Global.NormTheorems`, `Lib.General.NumberTheory.UpsilonValues`
- **Live Theorems (3):** `exists_eq_principalIdele_mul_norm`, `bijective_cmType_restrict`, `finAdeleIncl_adeleNorm_eq_mul_star`
- **Live Definitions (4):** `match_1_9`, `match_1_6`, `match_1_4`, `match_1_11`

### `Lib.ClassField.Global.NormTheorems`
- **Depends on (3):** `Lib.Adelic.Adeles.NormAbsValue`, `Lib.ClassField.HeckeL.HeckeContinuation`, `Lib.ClassField.Local.ArtinMapAtPlace`
- **Live Theorems (34):** `artinAt_units_trivial_iff_unramified`, `char_artinMap_principalIdele_eq_one`, `eq_1`, `second_inequality`, `ncard_above_mul_relIndex`, `char_artinMap_eq_one_iff`, `artin_reciprocity_cyclotomic`, `abelianLift_artinMap_eq_finprod`, `exists_mul_prod_eq_one`, `artinAt_trivial_iff_decompGroup_le`, `abelianLift_artinMap_adeleNorm`, `eventually_artinAt_eq_one` ...
- **Live Definitions (16):** `match_1_14`, `match_1_1`, `match_1_1`, `match_1_1`, `match_1_4`, `match_1_1`, `match_1_9`, `match_1_1`, `match_1_3`, `match_1_1`, `match_1_9`, `match_1_1` ...

### `Lib.ClassField.GreenbergWiles.ExtendCharacter`
- **Depends on (2):** `Lib.ClassField.GaloisCohomology.CupProduct`, `Lib.ClassField.Places.CyclotomicCharacter`
- **Live Theorems (8):** `index_formula`, `exists_monoidHom_extend`, `card_hom_lattice_eq_card_equivariant`, `cokerKerIndex_eq_pow_finrank`, `cokerKerIndex_natCast_eq_of_ne_zero`, `eq_1`, `cokerKerIndex_mul_of_exact`, `cokerKerIndex_comp`
- **Live Definitions (3):** `cokerKerIndex`, `match_1_7`, `match_1_2`

### `Lib.ClassField.GreenbergWiles.SelmerMembership`
- **Depends on (2):** `Lib.ClassField.Places.Conjugation`, `Lib.General.NumberTheory.ZeroSymmetry`
- **Live Theorems (47):** `bijective_orbits`, `level_notMem`, `mem_and_conj_mem`, `ofBase_mem_sUnits`, `isPlaceOver`, `residue_eq_one_of_pow_prime_eq_one`, `exists_apply_eq_nsmul`, `selmerModule_mono`, `instNonemptyPlaceAboveS`, `hasFewCocycles_of_central`, `isOfFinOrder_of_norm_eq_one`, `eq_zero_on_decompGroup` ...
- **Live Definitions (62):** `match_1_20`, `match_7`, `match_1_39`, `fixedSUnitsRep`, `floorDiff`, `valRing`, `match_1_1`, `match_1_3`, `liftToSubgroup`, `match_1_33`, `match_1_18`, `instMulActionPlaceAboveS` ...

### `Lib.ClassField.HeckeCharacter.CharacterDefs`
- **Depends on (1):** `Lib.ClassField.HeckeL.EulerProduct`
- **Live Theorems (3):** `apply_eq`, `baseChange_apply_coe_toFun`, `finite_ramified`
- **Live Definitions (10):** `finPart`, `HeckeChar`, `HasWeight`, `charsTrivialOnRat`, `baseChange`, `match_1`, `casesOn`, `atUnif`, `divStar`, `AutChar`

### `Lib.ClassField.HeckeCharacter.CharacterLevels`
- **Depends on (2):** `Lib.ClassField.HeckeCharacter.CharacterDefs`, `Lib.ClassField.Places.AdeleNorm`
- **Live Theorems (4):** `finite_u1_classGroup`, `isOpen_integralU1`, `exists_divStar`, `mem_integralU1_of_snd_eq_one`
- **Live Definitions (5):** `integralU1`, `reduceU1`, `match_1`, `match_1_1`, `rationalU1`

### `Lib.ClassField.HeckeCharacter.LevelModulus`
- **Depends on (6):** `Lib.Adelic.CuspForms.ClassReps`, `Lib.Adelic.CuspForms.SmoothFormPairing`, `Lib.DiscreteSeries.FlenstedJensen.TailBounds`, `Lib.Weil.CompactLift.BranchingPeriod`, `Lib.Weil.DualPair.ThetaIntegralLaws`, `Lib.Weil.Unramified.UniformiserScalar`
- **Live Theorems (71):** `eq_1`, `eq_zero_of_innerAt_self`, `instFiniteDimensionalComplexLevelForm`, `eq_1`, `norm_map_det_gram_le`, `intertwines`, `mixedCartan_mulVec_cartanProduct`, `lIMC`, `eq_1`, `hasLeftInv`, `apply_det_eq_charOfTamePart`, `apart` ...
- **Live Definitions (48):** `LevelForm`, `match_1_1`, `ChosenIndex`, `fintypeTwist`, `instNormedAddCommGroupLevelForm`, `instModuleComplexLevelForm`, `noConfusion`, `TwistIndex`, `levelOfSubgroup`, `liftMod`, `mixedCartan`, `integralForms` ...

### `Lib.ClassField.HeckeCharacter.SplittingCharExists`
- **Depends on (1):** `Lib.ClassField.Global.CMNorms`
- **Live Theorems (1):** `nonempty_splittingChar`
- **Live Definitions (2):** `match_1_19`, `match_1_4`

### `Lib.ClassField.HeckeCharacter.SplittingCharOnU1`
- **Depends on (4):** `Lib.ClassField.GreenbergWiles.ExtendCharacter`, `Lib.ClassField.HeckeCharacter.CharacterLevels`, `Lib.ClassField.Places.UnramifiedCharacters`, `Lib.Weil.Construction.PairDefs`
- **Live Theorems (30):** `exists_baseChange_finPart_locIdele`, `hasWeight_rankTwist`, `upsilonU1_hasWeight`, `eq_of_mem_integralU1`, `norm_map_chiFin`, `exists_chiFin_pow_eq_prod`, `norm_map_unitary`, `exists_mem_tameChars`, `baseChange_upsilonU1`, `baseChange_finPart_locIdele`, `isUnit_reduceAt_unitary`, `one` ...
- **Live Definitions (12):** `match_1_1`, `match_1_1`, `match_1_1`, `match_1_1`, `tameChars`, `match_1`, `match_1_1`, `match_1_1`, `match_1_1`, `match_1_1`, `match_1_1`, `match_1_1`

### `Lib.ClassField.HeckeL.AutCharLFunction`
- **Depends on (2):** `Lib.ClassField.HeckeCharacter.SplittingCharOnU1`, `Lib.ClassField.HeckeL.HeckeContinuation`
- **Live Theorems (10):** `congr_simp`, `charUnramifiedAt`, `charUnramifiedAt_toAlgebraic`, `toAlgebraic_locIdele`, `isHeckeOfType`, `baseChange_apply_inf`, `atUnif_star`, `charUnramifiedAt_upsilon`, `L_ne_zero`, `isHeckeOfType_finPart`
- **Live Definitions (3):** `toAlgebraic`, `L`, `toAlgebraic`

### `Lib.ClassField.HeckeL.EulerProduct`
- **Depends on (2):** `Lib.Adelic.Adeles.AdeleIdempotent`, `Lib.ClassField.GaloisCohomology.CyclicClass`
- **Live Theorems (36):** `sum`, `sum_out_mul`, `frequently_prime_q`, `locIdele_mem_idelesUnitOff`, `locIdele_of_ne`, `mem_span_fixed`, `hasPrimeDensity_card_degree_one`, `finite_idele_val_ne_one`, `eulerProd_eq_exp`, `eventually_unramified`, `ideleAt_locIdele`, `idelesUnitOff_mono` ...
- **Live Definitions (18):** `IsHeckeOfType`, `locFullIdele`, `match_1_1`, `match_1_1`, `CharUnramifiedAt`, `unitsMapNonUnital`, `principalIdele`, `match_1_1`, `eulerProd`, `HasPrimeDensity`, `heckeCoeff`, `idelesUnitOff` ...

### `Lib.ClassField.HeckeL.HeckeContinuation`
- **Depends on (4):** `Lib.Adelic.Adeles.AdelicModulus`, `Lib.Adelic.Adeles.MatrixApprox`, `Lib.ClassField.Places.AdeleNorm`, `Lib.General.Analysis.HolomorphicIntegral`
- **Live Theorems (17):** `continuous_adelicTent`, `tate_integral`, `ideleModule_principal_eq_one`, `exists_hasPrimeDensity`, `pow`, `norm_heckeCoeff_le`, `instPolishSpaceMixedSpaceOfNumberField_lib`, `exists_analyticAt_one_eulerProd`, `ideleModule_pos`, `continuous_ideleModule`, `norm_eq_one`, `exists_abs_sub_thetaSum_le` ...
- **Live Definitions (9):** `principalIdeles`, `match_1_3`, `adelicTent`, `match_1_1`, `match_1_6`, `ideleModule`, `match_1_1`, `match_1_13`, `match_1_3`

### `Lib.ClassField.Local.ArtinMapAtPlace`
- **Depends on (5):** `Lib.Adelic.Cartan.ProjectiveModules`, `Lib.ClassField.GaloisCohomology.CyclicNorm`, `Lib.ClassField.Places.AdeleNorm`, `Lib.ClassField.Places.DecompositionLocal`, `Lib.ClassField.Places.TameInertia`
- **Live Theorems (41):** `false_of_isTotallyComplex`, `exists_resH2_cyclicClass_eq_zero`, `abelianLift_artinAt`, `artinAt_eq_of_localArtin_eq`, `isClassOfInv_classOfInv`, `pairMapH2_classOfInv`, `classOfInv_bijective`, `isTotallyPositive_of_isTotallyComplex`, `exists_inertia_eq_localArtin`, `isLocalArtin_localArtin`, `abelianLift_artinAt_principal`, `congr_simp` ...
- **Live Definitions (26):** `match_1_3`, `match_1_6`, `match_1_4`, `match_1_4`, `match_1_1`, `match_1_1`, `match_1_2`, `match_1_1`, `match_1_1`, `match_1_2`, `match_1_1`, `tameGenerator` ...

### `Lib.ClassField.LocalDuality.CrystallineDuality`
- **Depends on (3):** `Lib.CM.FormalGroup.FormalHeight`, `Lib.PadicHodge.BlochKato.BlochKato`, `Lib.Weil.Construction.FockThetaFunctions`
- **Live Theorems (3):** `relIndex_dvd_of_orthogonal`, `index_mul_index_dual`, `exists_perfect_pairing`
- **Live Definitions (7):** `match_1_8`, `match_1_1`, `match_1_1`, `match_1_12`, `match_1_10`, `match_1_14`, `match_1_6`

### `Lib.ClassField.Places.AdeleNorm`
- **Depends on (3):** `Lib.Adelic.Adeles.IdeleHilbert90`, `Lib.Adelic.Adeles.RationalPoints`, `Lib.General.Groups.ArtinDefs`
- **Live Theorems (22):** `exists_sup_idelesUnitOff_eq_top`, `pow_classNumber_mem_principal_sup`, `exists_idele_classGroup_hom`, `exists_valuation_eq_of_mem_sup`, `finiteIndex_idele_subgroup_of_isOpen`, `units_map_adeleNorm_star`, `finAdeleIncl_adeleNorm`, `continuous_adeleNorm`, `exists_idele_divisor_hom`, `adeleNorm_algebraMap`, `instFinite𝔸f`, `exists_valuation_eq_exp_mul` ...
- **Live Definitions (3):** `adeleNorm`, `match_1_6`, `localNorm`

### `Lib.ClassField.Places.Conjugation`
- **Depends on (2):** `Lib.ClassField.Global.Avatars`, `Lib.ClassField.Places.SelmerDefs`
- **Live Theorems (17):** `eq_1`, `star_mem_placesDividing`, `eq_1`, `artinMap_star`, `continuous_conjGal`, `eq_1`, `apply_idOrConjInv`, `cycChar_eq_one_of_mem_inertiaAbove`, `cmConj_conjGal_smul`, `conjPlace_conjGal`, `conjPlace_star`, `conjPlace_conjPlace` ...
- **Live Definitions (4):** `match_1_1`, `conjPlace`, `idOrConjInv`, `match_1_1`

### `Lib.ClassField.Places.CyclotomicCharacter`
- **Depends on (1):** `Lib.ClassField.Places.ProfiniteGalois`
- **Live Theorems (30):** `cycCharMod_surjective`, `pow_dvd_cycChar_sub_iff`, `cycCharMod_eq_of_isPrimitiveRoot`, `eq_of_val_sub_lt_one`, `cycCharMod_eq_iff`, `cycCharMod_of_mem_inertiaGroup`, `cycCharMod_prime_pow_eq`, `map_cycCharMod_mul`, `cycCharMod_eq_one_iff`, `cycChar_eq_of_equivariant`, `cycCharMod_eq_iff_unitsRep`, `instIsCyclotomicExtensionSingletonNatSetRatSubtypeΩMemIntermediateFieldCycloField` ...
- **Live Definitions (4):** `match_1_1`, `cycloField`, `cycloGalGroup`, `rootPowHom`

### `Lib.ClassField.Places.DecompositionLocal`
- **Depends on (1):** `Lib.ClassField.Places.FrobeniusOnRoots`
- **Live Theorems (29):** `ordRat_smul`, `isUniformiser_iff`, `decompGroup_le`, `decompGroup_spec`, `eq_1`, `exists_isFrob`, `nonempty_isCompletionEmb_of_isPadicAt`, `ramification_in_tower`, `exists_uniformiser`, `equivariant`, `exists_comap_intQpBar_eq`, `valRingBelow_eq` ...
- **Live Definitions (13):** `match_1_1`, `EmbeddedNumberField`, `IsCompletionEmb`, `toAlgebra`, `cocycleKer`, `IsPadicAt`, `match_1_1`, `instEmbeddedNumberFieldOfNumberFieldOfAlgebraΩ`, `match_1_3`, `match_1_1`, `match_1_1`, `toMulSemiringAction` ...

### `Lib.ClassField.Places.FrobeniusOnRoots`
- **Depends on (1):** `Lib.ClassField.Places.PadicDecomposition`
- **Live Theorems (4):** `apply_eq_pow_of_isFrob`, `valuation_natCast_eq_one`, `exists_apply_eq_pow`, `isUniformiser_ell`
- **Live Definitions (2):** `match_1_3`, `match_1_1`

### `Lib.ClassField.Places.LocalDefs`
- **Depends on (2):** `Lib.ClassField.GaloisCohomology.CyclicClass`, `Lib.General.Analysis.OstrowskiTaussky`
- **Live Theorems (0):** _none_
- **Live Definitions (14):** `localArtin`, `IsUniformiser`, `ker`, `IsClassOfInv`, `toHom`, `fixedFieldOf`, `classOfInv`, `cycCharMod`, `abelianLift`, `IsLocalArtin`, `ofBase`, `residueCard` ...

### `Lib.ClassField.Places.PadicDecomposition`
- **Depends on (2):** `Lib.ClassField.Places.UnramifiedCharacters`, `Lib.PadicHodge.PeriodRings.CpIntegers`
- **Live Theorems (12):** `ax_exists_near_fixed`, `denseRange_emb_padicAlgCl`, `residueCard_padic`, `norm_pow_sub_one_le_norm_sub_one`, `norm_zeta_sub_one_pow`, `valuation_comap_intQpBar_lt_one`, `pow_le_norm_aeval`, `isLocalGalois_localFieldOf`, `exists_inducesPlace`, `pClos`, `isLocalGalois_padic`, `exists_algebraic_of_fixed_near_one`
- **Live Definitions (7):** `match_1_1`, `match_1_3`, `match_1_5`, `InducesPlace`, `match_1_7`, `match_1_1`, `IsCompletionGroup`

### `Lib.ClassField.Places.ProfiniteGalois`
- **Depends on (1):** `Lib.ClassField.Places.LocalDefs`
- **Live Theorems (21):** `isClosed_setOf_smul`, `isLocallyConstant_smul`, `exists_galois_restrict`, `instIsAlgClosureΩOfCharZero`, `finrank_fixedFieldOf`, `instCompactSpaceSubtypeMemSubgroup_lib`, `isOpenEmbedding_galois_restrict`, `fixedFieldOf_fixingSubgroup`, `instIsClosedCoeSubgroupOfContinuousMul_lib`, `ofBase_bijective`, `instNumberFieldSubtypeMemIntermediateFieldFixedFieldOf`, `isClosedEmbedding_galois_restrict` ...
- **Live Definitions (2):** `match_1_1`, `fieldEmb`

### `Lib.ClassField.Places.SelmerDefs`
- **Depends on (4):** `Lib.Adelic.Adeles.LocalComponents`, `Lib.ClassField.HeckeCharacter.CharacterLevels`, `Lib.ClassField.Local.ArtinMapAtPlace`, `Lib.General.Algebra.FittingDuality`
- **Live Theorems (20):** `isLocallyConstant`, `exists_ideleChar`, `instFaithfulSMulPadicIntPadicAlgCl_lib`, `toIsCMField`, `cmConj_algebraMap`, `exists_mem_of_mem_adjoin`, `dvd_iff_norm_le`, `instCompactSpaceSubtypePadicAlgClMemSubalgebraPadicIntValSetRangeFiniteGaloisIntermediateFieldPadicMinMkIntegerNNRealValuationRestrictScalars_lib`, `instIsDirectedOrderCoeffRing`, `length_le_of_card_dvd_or_le`, `instContinuousSMulPadicIntPadicAlgCl_lib`, `eventually_exists_isLatticeIn` ...
- **Live Definitions (21):** `match_1_3`, `instFintypeElemFinPlacePlacesDividing`, `IsFromU1`, `toEmbeddedNumberField`, `tateTwist`, `selmerModule`, `shaOdd`, `IsLatticeIn`, `shaLocalSet`, `casesOn`, `locConst`, `match_1_1` ...

### `Lib.ClassField.Places.TameInertia`
- **Depends on (1):** `Lib.ClassField.GaloisCohomology.SylowReduction`
- **Live Theorems (9):** `ne_zero_of_tame_root`, `exists_inertia_smul_eq_of_pow_eq`, `vPowI`, `inertia_fixes_root_of_unit`, `smul_root_eq_ratio_mul`, `valuation_smul_div_sub_one_lt_one`, `tame_inertia`, `exists_inertia_smul_eq_of_orbit_subset`, `inertia_pow_smul_div`
- **Live Definitions (4):** `match_1_8`, `match_1_4`, `match_1_1`, `match_1_6`

### `Lib.ClassField.Places.UnramifiedCharacters`
- **Depends on (3):** `Lib.ClassField.Places.CyclotomicCharacter`, `Lib.General.Algebra.AdicRingHomExt`, `Lib.General.Groups.ArtinDefs`
- **Live Theorems (57):** `existsUnique_unramified_char`, `val_pow_eq_iff_mul_ordRat`, `exists_smul`, `isEquiv`, `valuation_residueCard_lt_one`, `val_lt_one`, `congr_simp`, `of_finite`, `mem_placeOfEmb`, `isUniformiser_iff`, `exists_above`, `frobenius_spec` ...
- **Live Definitions (16):** `placeOfEmb`, `match_1_1`, `centrePrime`, `match_1_1`, `inducedPrime`, `match_1_1`, `match_1_1`, `match_1_1`, `match_1_1`, `weightEmbedding`, `match_1_2`, `match_1_1` ...

## Lib.Cohomology

### `Lib.Cohomology.Duality.Contraction`
- **Depends on (2):** `Lib.Cohomology.Etale.ConnectedComponents`, `Lib.Cohomology.Hodge.HodgeSite`
- **Live Theorems (45):** `isCohomEquiv_constToZeros`, `tMe`, `isLocallyEverything_ker_toZerosCoeff`, `lerayHirsch_mapRange_comp`, `longExact_hom`, `bijective_total_iff_isBijective`, `isCohomDense_botLocus`, `congr_simp`, `dies_near`, `exists_notMem_eq_top`, `shortExact_nsmul_abCoker`, `map_eq` ...
- **Live Definitions (46):** `match_1_1`, `IsLerayHirschBasis`, `tensorPoint`, `onElements`, `match_1`, `TestOver`, `dT`, `sectionLift`, `match_1_1`, `Theory`, `match_1_1`, `InvertsPrime` ...

### `Lib.Cohomology.Etale.BijectiveComparisons`
- **Depends on (2):** `Lib.Cohomology.Hodge.WitnessCocycles`, `Lib.General.Algebra.TangentNakayama`
- **Live Theorems (65):** `bijectiveUpTo_congr`, `precomp_of_bijective`, `injective_f`, `bijectiveUpTo_of_cech_pred`, `trans_iff`, `eq_zero_of_delta_eq_zero`, `isBijective_iff_of_coeff_iso`, `bijective_succ_family`, `isBijective_congr`, `comm_f`, `isBijective_of_adj`, `bij` ...
- **Live Definitions (27):** `HasUnivPoints`, `f`, `StepwiseFourLemma`, `LongExactSeq`, `lift`, `casesOn`, `δ`, `B`, `match_1_1`, `Hom`, `contravariant`, `covariant` ...

### `Lib.Cohomology.Etale.ClosedClasses`
- **Depends on (2):** `Lib.Cohomology.Etale.BijectiveComparisons`, `Lib.General.Geometry.LocalTerms`
- **Live Theorems (23):** `of_bijective`, `of_preimage_le`, `isCohomEquiv`, `exists_idempotent_dvd_of_notMem`, `map_map`, `hasZariskiDescent`, `comap`, `inf`, `hcongr_4`, `isCohomEquiv_of_fromPreimage`, `eq_zero_of_zero_ring`, `pushBij` ...
- **Live Definitions (9):** `eKM`, `match_1_23`, `match_1_3`, `match_1_17`, `match_1_19`, `match_1_1`, `match_1_1`, `match_1_1`, `match_1_5`

### `Lib.Cohomology.Etale.ConnectedComponents`
- **Depends on (3):** `Lib.Cohomology.Etale.ClosedClasses`, `Lib.Cohomology.Etale.TestRings`, `Lib.PadicHodge.PeriodRings.ThetaKernel`
- **Live Theorems (80):** `nonempty`, `exists_compatible_roots`, `pointMap_algBaseChange_unit_bijective`, `ker_theta`, `baseChange`, `isFilteredColimit_locConstSpec`, `eq_2`, `isRelAffine_zeroPoints`, `baseChangeMap_bijective_iff`, `toIsDomain`, `thetaIso_hom_one_tmul`, `fcBij` ...
- **Live Definitions (93):** `pdQuotientMk`, `match_1_4`, `restrictScalars`, `restrict`, `match_1_1`, `PadicCompletion`, `mk`, `tensorWith`, `match_1_3`, `pbO`, `match_1_1`, `Cell` ...

### `Lib.Cohomology.Etale.Functoriality`
- **Depends on (1):** `Lib.General.LinearAlgebra.Base`
- **Live Theorems (27):** `toAdditive`, `pull_whiskerRight`, `toPreservesFiniteColimits`, `of_isIso`, `mono`, `map_id`, `mapExactFunctor_mapExactFunctor`, `whisker`, `mapExactFunctor_naturality`, `eq_1`, `id_pull`, `toPreservesFiniteLimits` ...
- **Live Definitions (49):** `mapₗ`, `id`, `act`, `Cancels`, `isoOfAppBijective`, `snd`, `IsLocallyEverything`, `IsCohomDense`, `ι`, `mapHom`, `H`, `pushHom` ...

### `Lib.Cohomology.Etale.RelativeChains`
- **Depends on (2):** `Lib.Cohomology.Etale.ClosedClasses`, `Lib.Cohomology.Hodge.CupProduct`
- **Live Theorems (19):** `mk_eq_zero`, `instIsIsoFunctorAbProd`, `mem_of_map_eq_zero`, `shortExact_triple`, `sum_map_eq_zero_of_relationLocus`, `isCohomEquiv_of_le`, `map_comp`, `instHasFlatValuesObjFunctorTypeAbFreeAb`, `shortExact`, `cohomology_eq_zero_of_locallyZero`, `excision`, `isCohomEquiv_iff_subsingleton` ...
- **Live Definitions (7):** `zSec`, `prod`, `map`, `locallyZero`, `match_1_3`, `match_1_1`, `relationLocus`

### `Lib.Cohomology.Etale.TestRings`
- **Depends on (2):** `Lib.Cohomology.Etale.Functoriality`, `Lib.General.Algebra.AdicRingHomExt`
- **Live Theorems (21):** `exists_associated_localization`, `locallyConstant_mem_of_indicator`, `instIsAlgClosedResidueField_lib`, `isTest_of_preValuationRing`, `isComparableRing_of_associated`, `isReduced`, `toIsAIC`, `instIsAICLocalSubtypeMemValuationSubring`, `instIsAICLocal`, `quotient`, `isComparableRing`, `baseRingMap_map` ...
- **Live Definitions (19):** `mapOnTests`, `Components`, `pointsToBase`, `zeroPoints`, `HasCohomDenseImage`, `IsAICLocal`, `map`, `match_1_1`, `PointFunctor`, `baseRingMap`, `IsTest`, `casesOn` ...

### `Lib.Cohomology.Hodge.CupProduct`
- **Depends on (1):** `Lib.Cohomology.Etale.BijectiveComparisons`
- **Live Theorems (44):** `exP`, `cup_comp_homClass_left`, `naturality`, `comp_of`, `comp_id`, `instHasFlatValuesCompAddCommGrpCat`, `comp_homClass_eq`, `instAdditiveAbFunctorObjFunctorFlipAbTensor`, `bijective_totalH`, `comp_assoc`, `eq_1`, `eq_1` ...
- **Live Definitions (15):** `mapThenComp`, `HasFlatValues`, `comp`, `addCommGroupH`, `abTensor`, `pullbackAlong`, `homClass`, `cup`, `cup`, `TotalH`, `toTotalH`, `sectionEquiv` ...

### `Lib.Cohomology.Hodge.HodgeSite`
- **Depends on (2):** `Lib.Cohomology.Etale.RelativeChains`, `Lib.General.Geometry.OpenSubfunctors`
- **Live Theorems (43):** `extClass_sign_comm`, `range_pointMap_prod`, `abTensor_shortExact`, `cocycle_comp`, `isChartCovered`, `prod`, `instHasFlatValuesModuleCoeffOfCharZero`, `existsUnique_tensor_desc`, `etale_polyEval_iff`, `hcongr_7`, `hcongr_5`, `shortExact_extension` ...
- **Live Definitions (57):** `match_1_7`, `match_1_3`, `hodgeCoeff`, `Cocycle`, `withIndex`, `polyEval`, `match_1_1`, `match_1_1`, `toAway`, `match_1_5`, `match_1_3`, `tensorInr` ...

### `Lib.Cohomology.Hodge.WitnessCocycles`
- **Depends on (1):** `Lib.Cohomology.Etale.Functoriality`
- **Live Theorems (14):** `hom_ext`, `pull_cocycleClass`, `instEpiFunctorAbπ`, `desc_of`, `sum_app_apply`, `exists_map_extClass_comp`, `congr_simp`, `proj_boundary_of_eq_zero`, `instProjectiveFunctorAbObjTypeFreeAbReprBy`, `map_cocycleClass`, `hom_ext`, `shortExact_cokerBoundary` ...
- **Live Definitions (22):** `match_1`, `match_1_1`, `cokerBoundary`, `match_1_1`, `cocycleClass`, `boundary`, `homReprEquiv`, `mk`, `abCoker`, `noWitness`, `desc`, `desc` ...

### `Lib.Cohomology.PointClass.GaloisRep`
- **Depends on (3):** `Lib.General.Geometry.Lefschetz`, `Lib.PadicComparison.HodgeTate.HodgeTateVectors`, `Lib.Shimura.Eigenspace.EigenQuotient`
- **Live Theorems (40):** `congr_simp`, `sum_minor_eq_mul_det`, `map_zero`, `symbolClass_one`, `cup_pointClass`, `teichmullerLift_epsTilt`, `hasZariskiDescent_hodgeCoeff`, `hodgeTateMap_symbolClass`, `exists_diagonal_class`, `depth_vanishing`, `hodge_excision`, `hodge_vanishing_along_diagonal` ...
- **Live Definitions (86):** `match_1_10`, `IsLocalSymbol`, `constMap`, `ofCoord`, `match_1_15`, `match_1_23`, `match_1_1`, `match_1_7`, `match_1_1`, `match_1_1`, `match_1_13`, `match_1_1` ...

### `Lib.Cohomology.ProjectiveLine.NormalizationPullback`
- **Depends on (3):** `Lib.General.Geometry.ProperAtlas`, `Lib.PadicComparison.Duality.IntegrationOverLine`, `Lib.PadicComparison.Primitive.TiltedTheory`
- **Live Theorems (80):** `ext`, `preimage_fieldLocus_not`, `exists_unit_smul_eq`, `evalZero_comp`, `isAffinelyCovered_projLinePow`, `mem_offPoints_iff`, `isDetectedAtPoints_projLine`, `charTwist_comp_discToTorus_assoc`, `exists_chart_coords`, `pull_etaOneClass`, `instHasFlatValuesObjAbFunctorFunctorAbTensor`, `eq_comp_structureMap_of_ker_le` ...
- **Live Definitions (83):** `match_1_2`, `match_1`, `twoDiscs`, `testSpec`, `testUnitLocus`, `offClosedFibre`, `match_1_1`, `affinePoint`, `evalZero`, `oneSub`, `rootPairs`, `structurePt` ...

### `Lib.Cohomology.ProperBaseChange.ProperBaseChange`
- **Depends on (1):** `Lib.Cohomology.ProperBaseChange.ValuativeDensity`
- **Live Theorems (14):** `of_isPullback`, `exists_noetherian_fg_filtration`, `isLocalization_away`, `raP`, `hasCohomDenseImage_of_surjective`, `isCohomContinuous`, `line_mayer_vietoris`, `instIsScalarTowerSubtypeMemSubring_lib`, `eventually_mem_span_closure`, `instIsIntegrallyClosedInSubtypeMemSubringOfIsAIC`, `exists_split_mayer_vietoris`, `proper_base_change` ...
- **Live Definitions (38):** `match_1_26`, `match_1_5`, `match_1_16`, `match_1_54`, `match_1_1`, `match_1_17`, `match_1_30`, `match_1_25`, `aicSubrings`, `match_1_22`, `match_1_3`, `match_1_2` ...

### `Lib.Cohomology.ProperBaseChange.ValuativeDensity`
- **Depends on (1):** `Lib.Cohomology.Etale.ConnectedComponents`
- **Live Theorems (46):** `isRelAffine_killingPlaces`, `injective_map_valuationSubring`, `instPerfectRingCarrierObjCommAlg`, `isProperOver`, `instIsScalarTowerAinfOFlatCarrier`, `perfectRing_monoidAlgebra`, `mem_fractionGraph`, `exists_smul_eq`, `exists_factor_residueField`, `of_acyclic`, `isProperOver_placeSpace`, `exists_perfection_quotient` ...
- **Live Definitions (67):** `finiteSubring`, `placeSpaceMap`, `match_1_7`, `denominator`, `match_1_13`, `match_1_3`, `PerfectAlg`, `fractionGraph`, `prime`, `casesOn`, `match_2`, `PlaceField` ...

### `Lib.Cohomology.SmoothBaseChange.SmoothBaseChange`
- **Depends on (2):** `Lib.ClassField.Places.DecompositionLocal`, `Lib.Cohomology.ProjectiveLine.NormalizationPullback`
- **Live Theorems (13):** `exists_primitive_period_comparison`, `exists_ellAdicCoeff_modShortExact_pow`, `mem_of_isClosedClass_of_isCharting`, `isCohomEquiv_generic_fibre`, `instIsScalarTowerPadicIntZMod_lib`, `isBijective_algToBaseChange`, `comp`, `map_galoisAction`, `finite_H_ellAdicCoeff`, `bijective_ellAdicPull`, `ellMod`, `exists_isCharting` ...
- **Live Definitions (19):** `IsBijectiveOn`, `ellAdicPull`, `ellAdicCohom`, `match_1_1`, `instAlgebraPadicInt_lib`, `match_1_1`, `geomPoints`, `algToBaseChange`, `ellAdicCoeff`, `match_1_12`, `match_1_7`, `IsCharted` ...

## Lib.Cyclotomic

### `Lib.Cyclotomic.OddSha.OddShaBound`
- **Depends on (2):** `Lib.ClassField.GaloisCohomology.TameCocycles`, `Lib.PadicHodge.Crystalline.RegularityFrobenius`
- **Live Theorems (19):** `exists_inertia_cycChar_eq`, `exists_kolyvagin_cocycles`, `exists_detecting_points_component`, `sum_floorDiff_dvd`, `reciprocity_mod_ell`, `not_cycloGalGroup_le_zeroSubgroup`, `sub_nsmul_mem_principalUnits`, `eq_of_mem_principalUnits`, `finite_vanishingCocycles`, `mem_cycloGalGroup_of_inertia`, `exists_frob_notMem`, `exists_detecting_points_cocycles` ...
- **Live Definitions (22):** `match_1_58`, `match_1_9`, `match_1_3`, `match_1_29`, `match_1_14`, `match_1_28`, `match_1_31`, `match_1_21`, `match_1_33`, `match_1_29`, `match_1_32`, `match_1_19` ...

## Lib.DiscreteSeries

### `Lib.DiscreteSeries.Bessel.BesselNormInvariance`
- **Depends on (1):** `Lib.DiscreteSeries.CuspKernel.BesselSchurBound`
- **Live Theorems (2):** `enorm_besselS_mul`, `enorm_integral_besselS_mul`
- **Live Definitions (0):** _none_

### `Lib.DiscreteSeries.Bessel.RealMeasures`
- **Depends on (2):** `Lib.DiscreteSeries.Bessel.UnipotentCoords`, `Lib.DiscreteSeries.Haar.RegularRepL2`
- **Live Theorems (23):** `exists_dilation`, `instIsUnimodularHaarBesselHaar`, `of_freeEntries`, `exists_tube`, `continuous_embedH`, `eq_1`, `eq_1`, `isUnimodularHaar_besselHaar₀`, `measurePreserving_conj_bessel`, `mem_besselU0_iff_apply`, `exists_measurePreserving_freeEntries`, `toSigmaFinite` ...
- **Live Definitions (9):** `match_1_1`, `match_1_1`, `match_1_1`, `match_1_15`, `IsUnimodularHaar`, `match_1_1`, `match_1_3`, `match_1_13`, `match_1_5`

### `Lib.DiscreteSeries.Bessel.UnipotentCoords`
- **Depends on (2):** `Lib.DiscreteSeries.Bruhat.BigCell`, `Lib.DiscreteSeries.Haar.HaarMass`
- **Live Theorems (30):** `lintegral_bruhat_coords`, `inclMatrix_gram_eq_one`, `instIsHermUnitComplexBesselIndexJ₁`, `conjTranspose_inclMatrix_mul`, `inclMatrix_gram_mul_eq_self`, `unipotentOf_mem_besselU0`, `toBesselH_mem`, `inclMatrix_gram_mul_eq_zero`, `liftUnitri_mem_besselU`, `exists_besselU_mul_toBesselH`, `norm_embedH_mul`, `isHermInvolution_J₁` ...
- **Live Definitions (27):** `besselHaar`, `FrameMat`, `UpperEntries`, `dualFrameCols`, `match_1_1`, `besselQuotMeasure`, `besselHaar₀`, `realFrameGram`, `definiteCols`, `IsFreeEntry₀`, `embedH`, `J₁` ...

### `Lib.DiscreteSeries.Bruhat.BigCell`
- **Depends on (4):** `Lib.DiscreteSeries.Bruhat.EichlerMaps`, `Lib.DiscreteSeries.Bruhat.FloorGroups`, `Lib.General.Measure.HaarModulus`, `Lib.General.Measure.SubgroupIntegral`
- **Live Theorems (143):** `inv_mul_simpleRootSum_mem`, `heisenbergElem_inv`, `toBorelSpace`, `isClosedEmbedding_unitary_coe`, `skewUnitMul_coe`, `eq_def`, `besselH_apply_eq_or`, `norm_psi`, `enorm_toReal_smul_le`, `heisenbergMeasure_mconv_dirac`, `measurable_integral`, `md_inv` ...
- **Live Definitions (50):** `descConv`, `IsDisintegration`, `match_1_1`, `toTraceOne`, `planeSumGram`, `match_1`, `md`, `match_1`, `skewUnitMul`, `ascConv`, `floorBasis`, `besselS` ...

### `Lib.DiscreteSeries.Bruhat.ComplexFloorMeasure`
- **Depends on (1):** `Lib.DiscreteSeries.Bessel.RealMeasures`
- **Live Theorems (17):** `realFrameGram_cellChart`, `eq_def`, `fun_cases_unfolding`, `exists_chart_ascConv_cellLaw`, `cellChart_mem`, `measurePreserving_normSq_sphereDensity`, `eq_1`, `eum`, `embedH_mem_floorGroup`, `map_orbitPoint_cellLaw_top`, `measurable_cellDensity`, `instIsProbabilityMeasureSubtypeUnitsMatrixSumFinϱMiddleIndexComplexMemSubgroupGeneralLinearGroupBesselIndexGMiddleGramOfNatMapκUEmbedHVolume` ...
- **Live Definitions (8):** `complexPlace`, `cellChart`, `fg`, `cellLaw`, `match_1_1`, `match_1_1`, `complexBasis`, `cellDensity`

### `Lib.DiscreteSeries.Bruhat.EichlerMaps`
- **Depends on (1):** `Lib.Adelic.Witt.FrameAction`
- **Live Theorems (7):** `leadingMinor_frameGram_besselU_mul`, `frameGram_eq_frameImage`, `exists_mulVec_eq_single_det`, `eichlerMap_mulVec`, `frameGram_inv`, `exists_unitary_eq_eichlerMap`, `eq_1`
- **Live Definitions (1):** `eichlerMap`

### `Lib.DiscreteSeries.Bruhat.FloorGroups`
- **Depends on (1):** `Lib.Adelic.Witt.FrameAction`
- **Live Theorems (57):** `unipotentBelow_le_besselU`, `weylElem_star`, `superdiag_conj_eq`, `fBF`, `floorWeyl_mem_floorGroup`, `orbitPoint_eq_iff`, `mem_unitriGroup_of_mem_besselU`, `eq_1`, `floorGroup_zero`, `inclMatrix_val_mulVec`, `oppositeIndex_spec`, `weylElem_update` ...
- **Live Definitions (12):** `GT`, `orbitPoint`, `unitriGroup`, `floorUnipotent`, `match_1`, `oppositeIndex`, `match_1`, `weylOn`, `weylElem`, `floorOf`, `unipotentBelow`, `floorWeyl`

### `Lib.DiscreteSeries.Character.FormalDegree`
- **Depends on (1):** `Lib.GLn.SchurModule.SchurOrthogonality`
- **Live Theorems (38):** `eq_1`, `aCK`, `oCS`, `dAG`, `eMB`, `tAl`, `uEM`, `tRN`, `eq_1`, `eq_1`, `eLO`, `eSK` ...
- **Live Definitions (39):** `match_1_2`, `match_1_22`, `match_1_1`, `kTypeChar`, `alternant`, `match_1_20`, `match_1_15`, `oO`, `match_1_16`, `match_1_1`, `oOI`, `match_1_7` ...

### `Lib.DiscreteSeries.CuspKernel.BesselSchurBound`
- **Depends on (1):** `Lib.DiscreteSeries.Bessel.UnipotentCoords`
- **Live Theorems (14):** `integrable_smul`, `eq_1`, `cSt`, `lintegral_enorm_sq`, `integral_inv_mul_translate`, `convolve_assoc`, `map_U`, `convolve_right`, `lintegral_sq_convolve_convolve_le`, `lSC`, `map_H`, `continuous_convolve` ...
- **Live Definitions (4):** `IsBesselFunction`, `convolve`, `casesOn`, `besselValueRep`

### `Lib.DiscreteSeries.CuspKernel.CircleMean`
- **Depends on (1):** `Lib.General.Analysis.ZpowSum`
- **Live Theorems (21):** `convolution_eq`, `apply_one_ne_zero`, `of`, `bounded`, `integral_idem_mul_eq_zero`, `comp`, `integral_skew_product`, `memLp_top`, `continuous`, `sq_lintegral_le`, `integral_eq_of_circle_mean`, `convolution_self` ...
- **Live Definitions (6):** `match_1`, `match_1_6`, `casesOn`, `IsBoundedMeasurable`, `IsIdempotentKernel`, `match_1_2`

### `Lib.DiscreteSeries.CuspKernel.SchurOrthogonality`
- **Depends on (4):** `Lib.DiscreteSeries.FlenstedJensen.FlenstedJensenInvariance`, `Lib.DiscreteSeries.Haar.RegularRepL2`, `Lib.DiscreteSeries.Rigidity.AnalyticVectors`, `Lib.General.LinearAlgebra.SmoothMatrices`
- **Live Theorems (56):** `sq_le_norm_det_blockDiagPart`, `integrable_bump_inv_smul`, `exists_eq_diagonal_exp`, `exists_analytic_path`, `eventually_exists_torus_entire_factor`, `dsCoeff_inv`, `continuous_dsCoeff`, `eq_1`, `hasDerivAt_smear`, `eDB`, `norm_det_blockDiagPart`, `dsCoeff_neg` ...
- **Live Definitions (38):** `lowerMask`, `match_1_3`, `smear`, `toL2`, `match_1_3`, `match_1_1`, `match_1_3`, `match_1_9`, `match_1_16`, `match_1_1`, `match_1_21`, `match_1_8` ...

### `Lib.DiscreteSeries.FlenstedJensen.FlenstedJensenInvariance`
- **Depends on (2):** `Lib.DiscreteSeries.Rigidity.CasimirBound`, `Lib.General.LinearAlgebra.ExpSurjective`
- **Live Theorems (16):** `fBE`, `iAF`, `aMI`, `weightMinors_mul_borel`, `dsCoeff_eq_flenstedJensen`, `twoRho_lt_twoRho`, `eq_1`, `iKN`, `flenstedJensen_eq_of_accretive`, `paramAddRho_lt_iff`, `weightMinors_oppBorel_mul`, `eq_1` ...
- **Live Definitions (9):** `match_1_1`, `match_1_30`, `match_1_37`, `match_1_12`, `match_1_10`, `match_1_8`, `match_1_3`, `match_1_2`, `match_1_1`

### `Lib.DiscreteSeries.FlenstedJensen.RepresentationDefs`
- **Depends on (2):** `Lib.DiscreteSeries.Haar.UnitaryNorm`, `Lib.General.LinearAlgebra.PartialDerivComm`
- **Live Theorems (52):** `conj_symm`, `parity`, `skewCoords_skewOfReal`, `val_cayleyChart_coe`, `negCount_one_and_neg_one`, `instHasGaussianIntegralMatrixHMulRealCastCardSumUniv`, `congr_simp`, `conjTranspose_logDerivU`, `negCount_sumElim`, `gap`, `lintegral_chart_rotate_le`, `exists_measurePreserving_equiv` ...
- **Live Definitions (62):** `circleScalar`, `paramAddRho`, `rootCone`, `IsDerivedAction`, `twoRho`, `ρ`, `unitaryLie`, `DifferentiableAtU`, `HasGap`, `haarU`, `HasLargeGap`, `IsCoeffMap` ...

### `Lib.DiscreteSeries.FlenstedJensen.TailBounds`
- **Depends on (1):** `Lib.DiscreteSeries.CuspKernel.SchurOrthogonality`
- **Live Theorems (4):** `measure_ball_le_integral_dsCoeff`, `integral_tail_le`, `half_le_norm_dsCoeff`, `norm_dsCoeff_sub_le`
- **Live Definitions (2):** `match_1_1`, `match_1_2`

### `Lib.DiscreteSeries.Haar.HaarMass`
- **Depends on (2):** `Lib.Adelic.QuotientMeasure.Unimodular`, `Lib.DiscreteSeries.FlenstedJensen.RepresentationDefs`
- **Live Theorems (34):** `integral_orbitMeasure_iwasawa`, `exists_integral_quotMeasure_push`, `eq_unitaryLiePart_add_I_smul`, `instIsMulRightInvariantSubtypeGeneralLinearGroupComplexMemSubgroupUVolume`, `cocompact_prod`, `isProbabilityMeasure_haarU`, `cayleyChart_col_injective`, `abs_det_logDerivU_col_eq_cayleyDensity`, `integral_tsum_orbit`, `rDF`, `differentiable`, `hasDerivAt_curve` ...
- **Live Definitions (25):** `match_1_1`, `SmoothU`, `match_1_9`, `match_1_1`, `unitaryLiePart`, `match_1_19`, `skewColumnEquiv`, `match_1_3`, `rightDeriv`, `rDM`, `match_1_6`, `match_1_3` ...

### `Lib.DiscreteSeries.Haar.RegularRepL2`
- **Depends on (1):** `Lib.DiscreteSeries.Haar.HaarMass`
- **Live Theorems (9):** `iUR`, `monoidHom_id`, `lintegral_decay_le`, `integral_decay_le`, `measure_ball_le_covering`, `instProperSpaceSubtypeGeneralLinearGroupComplexMemSubgroupU`, `measure_ball_ne_top_of_isProperMap`, `isCompact_U_norm_le`, `measure_sublevel_ne_zero`
- **Live Definitions (3):** `match_1_1`, `instMetricSpaceSubtypeGeneralLinearGroupComplexMemSubgroupU`, `rightRegularL2`

### `Lib.DiscreteSeries.Haar.UnitaryNorm`
- **Depends on (1):** `Lib.General.LinearAlgebra.HuaIntegral`
- **Live Theorems (10):** `isUnit`, `mem_unitary`, `norm_det`, `instIsHermInvolutionOfNatMatrixComplex`, `instIsHermInvolutionSignMatrix`, `norm_inv`, `isHermitian`, `mul_self`, `one_le_norm`, `det_ne_zero`
- **Live Definitions (3):** `skewOfReal`, `skewCoords`, `IsHermInvolution`

### `Lib.DiscreteSeries.Holomorphic.NearMaximum`
- **Depends on (1):** `Lib.Weil.Lift.Staircase`
- **Live Theorems (1):** `exists_near_max`
- **Live Definitions (0):** _none_

### `Lib.DiscreteSeries.Rigidity.AnalyticVectors`
- **Depends on (2):** `Lib.DiscreteSeries.Rigidity.CasimirBound`, `Lib.General.LinearAlgebra.ExpSurjective`
- **Live Theorems (11):** `coeffMap_eq_zero`, `sICK`, `mul_E`, `form_E_eq_sign_mul`, `norm_apply_le_of_mem_filtration`, `cKBH`, `exists_innerProductSpace`, `mem_orthogonal_filtration_of_casimirK`, `form_apply_eq_form_inv_apply`, `f`, `isCoeffMap`
- **Live Definitions (13):** `match_1_25`, `match_1_6`, `match_1_10`, `KInv`, `match_1_23`, `match_1_1`, `match_1_5`, `match_1_1`, `match_1_8`, `match_1`, `match_1`, `match_3` ...

### `Lib.DiscreteSeries.Rigidity.CasimirBound`
- **Depends on (2):** `Lib.DiscreteSeries.FlenstedJensen.RepresentationDefs`, `Lib.General.LinearAlgebra.CommonEigenvectors`
- **Live Theorems (40):** `inC`, `exHV`, `mSMS`, `aaB`, `abs_lowestKType_le`, `cECK`, `eWW`, `neg`, `signs_one`, `cES`, `finite_filtration`, `apply_eq_sum` ...
- **Live Definitions (12):** `IsUnitaryCasimirGe`, `match_1`, `generatedBy`, `filtration`, `casimirKValue`, `adTwist`, `wWt`, `word`, `match_1_3`, `match_1_1`, `match_1_1`, `match_1`

### `Lib.DiscreteSeries.Rigidity.KernelFixes`
- **Depends on (1):** `Lib.DiscreteSeries.CuspKernel.SchurOrthogonality`
- **Live Theorems (15):** `re_integratedRep_dsKernel_pos`, `iR0`, `cD`, `rIP`, `iRFH`, `conj_dsKernel_neg`, `iRDC`, `integrable_smul_rep`, `exIP`, `exists_bump_conv_dsKernel`, `integral_conj_weightMinors_smul`, `map_integratedRep` ...
- **Live Definitions (5):** `match_1_3`, `match_1_1`, `match_1_7`, `integratedRep`, `match_1_11`

### `Lib.DiscreteSeries.Theta.JointHarmonicExists`
- **Depends on (3):** `Lib.DiscreteSeries.FlenstedJensen.FlenstedJensenInvariance`, `Lib.DiscreteSeries.Theta.OscillatorDefs`, `Lib.GLn.SchurModule.Nabla`
- **Live Theorems (31):** `joint_highest_prod_det`, `dPD`, `isPreJointHarmonic`, `swap`, `instFiniteComplexSubmoduleElemMvPolynomialPDegOfFintype`, `lVN`, `inner_X_mul`, `sCSR`, `iKH`, `hcongr_4`, `smLN`, `t2LV` ...
- **Live Definitions (11):** `instInnerProductSpaceComplexMvPolynomial_lib`, `match_1_5`, `match_1_1`, `match_1`, `match_1_3`, `pDeg`, `IsLayering`, `instNormedAddCommGroupMvPolynomialComplex_lib`, `pInD`, `casesOn`, `match_1_1`

### `Lib.DiscreteSeries.Theta.LocalThetaCorrespondence`
- **Depends on (3):** `Lib.DiscreteSeries.Rigidity.KernelFixes`, `Lib.DiscreteSeries.Theta.JointHarmonicExists`, `Lib.Weil.Fock.OscillatorPair`
- **Live Theorems (5):** `iDA`, `exists_bump_integratedRep_eq`, `swap`, `integratedRep_fix`, `re_inner_integratedRep_pos`
- **Live Definitions (1):** `match_1_22`

### `Lib.DiscreteSeries.Theta.OscillatorDefs`
- **Depends on (1):** `Lib.DiscreteSeries.FlenstedJensen.RepresentationDefs`
- **Live Theorems (10):** `canonical_commutation`, `gap`, `eq_1`, `sw2`, `gap'`, `isJointHighest`, `left`, `right`, `swap_oscRows_E`, `toIsMatch`
- **Live Definitions (24):** `std`, `casesOn`, `swap`, `vacuumWeight`, `fLap`, `pairSign`, `γ'`, `polR`, `σ`, `IRH`, `IsMatch`, `oscRows` ...

## Lib.GLn

### `Lib.GLn.Branching.BranchingVector`
- **Depends on (4):** `Lib.Adelic.Witt.FrameAction`, `Lib.GLn.SchurModule.RationalRep`, `Lib.General.LinearAlgebra.ExpSurjective`, `Lib.General.LinearAlgebra.SubmersionZero`
- **Live Theorems (65):** `eval_toPoly`, `ext_weylEval`, `eq_unfold`, `weylGram_mul_schur`, `diagramWeight_eq_succ_add`, `scalar_of_commute_schur`, `toPoly_schur`, `rsWK`, `cmWE`, `weylGram_mul_fockPairing`, `exists_dual_isometry`, `cmIE` ...
- **Live Definitions (14):** `blockScalar`, `weylNormSq`, `nRO`, `match_1`, `SpansBranchingMaps`, `squarePart`, `brV`, `match_1_6`, `match_1_1`, `match_1_41`, `comulMatrix`, `match_1_8` ...

### `Lib.GLn.Dual.DualWeights`
- **Depends on (2):** `Lib.Cohomology.Etale.TestRings`, `Lib.Weil.CompactLift.RallisFormula`
- **Live Theorems (1):** `exists_dual_pairing_of_isHCParam`
- **Live Definitions (0):** _none_

### `Lib.GLn.SchurModule.Nabla`
- **Depends on (1):** `Lib.General.Algebra.ZerosCostDegree`
- **Live Theorems (21):** `instGradedMonoidFinsuppProdNatMatrixPolySubmoduleNabla`, `rowSubst_rowSubst`, `eq_1`, `diagramWeight_add`, `detPow_zero`, `eq_1`, `fPC`, `eq_1`, `mem_nabla`, `map_jet`, `map_highestPoly`, `fockPairing_rowSubst` ...
- **Live Definitions (0):** _none_

### `Lib.GLn.SchurModule.RationalRep`
- **Depends on (1):** `Lib.GLn.SchurModule.Nabla`
- **Live Theorems (43):** `eq_1`, `diagramWeight_eq_of_fitsRanks`, `prod_tableauPoly_mem_nabla`, `eq_1`, `map_schur`, `sNB`, `liNB`, `cOLt`, `rowSubst_detPow`, `scNB`, `nCI`, `of_monomial` ...
- **Live Definitions (17):** `match_1_3`, `match_1_5`, `CTab`, `match_1_3`, `match_1_7`, `rExp`, `match_1_19`, `match_1_5`, `weylRep`, `cWt`, `match_1_17`, `HasLeadingTerm` ...

### `Lib.GLn.SchurModule.SchurOrthogonality`
- **Depends on (3):** `Lib.DiscreteSeries.Theta.LocalThetaCorrespondence`, `Lib.GLn.SchurModule.WeightRepBasic`, `Lib.Weil.Construction.DataProduct`
- **Live Theorems (14):** `continuous_schur`, `conj_gramForm`, `star_highestVector`, `eq_1`, `schur_orthogonality`, `gramForm_highestVector_self`, `algFormCoeff_apply`, `exists_intertwining_mean`, `instNonemptyWeylIndex`, `eq_stdSpace`, `exists_equiv_decrPosition`, `std_induction` ...
- **Live Definitions (3):** `ofAlgForm`, `match_1_1`, `algFormCoeff`

### `Lib.GLn.SchurModule.WeightRepBasic`
- **Depends on (3):** `Lib.Adelic.Adeles.RationalPoints`, `Lib.Adelic.CuspForms.DeltaForms`, `Lib.ClassField.Places.UnramifiedCharacters`
- **Live Theorems (10):** `weightRep_apply`, `schur_eq_one`, `weylRep_entry_mem`, `nablaBasis_eq_one`, `gramForm_apply`, `gramForm_conjWeylRep`, `map_weightRep`, `gramForm_map_weightRep`, `stdSpace_weightRep_apply`, `weylRep_map`
- **Live Definitions (12):** `hcParameter`, `weightRep`, `highestVector`, `AlgForm`, `conjWeylRep`, `decrPosition`, `IsHCParam`, `gramForm`, `conjWeylMatrix`, `integralAbove`, `weylGauge`, `algFormRep`

## Lib.GaloisRep

### `Lib.GaloisRep.BaseChange.BaseChangeEigenchar`
- **Depends on (3):** `Lib.GaloisRep.BaseChange.BaseChangeLevel`, `Lib.GaloisRep.BaseChange.ParahoricColumns`, `Lib.GaloisRep.BaseChange.WeilDataExtension`
- **Live Theorems (6):** `eq_1`, `iLMp`, `isLocalMatching_empty`, `tTI`, `exists_baseChange_isIwahoriEigen`, `exists_isWeakBaseChange_of_matching`
- **Live Definitions (16):** `match_1_16`, `match_1_30`, `IsLocalMatching`, `match_1_9`, `match_1_7`, `match_1_1`, `IsWeakBaseChange`, `match_1_3`, `match_1_25`, `match_1_1`, `match_1_5`, `match_1_3` ...

### `Lib.GaloisRep.BaseChange.BaseChangeLevel`
- **Depends on (4):** `Lib.Adelic.CuspForms.SmoothFormPairing`, `Lib.GLn.SchurModule.SchurOrthogonality`, `Lib.GaloisRep.BaseChange.BaseChangePlaces`, `Lib.LocalGL.Iwahori.SortedExponents`
- **Live Theorems (22):** `isUnitary_localFormRep`, `le_span_isSphericalOff`, `isLocalRetraction_atSplit`, `exists_remaining_places`, `heckeSplit_comp_baseChangeGf`, `notMem_inertia_of_comap_ne`, `exists_baseChange_level`, `hasHeckePolyAt_iff`, `finite_formTranslation_levelSpace`, `exists_inf_trivialOn_le`, `isNormRoot_of_one_side`, `supportedOn_le_trivialOn` ...
- **Live Definitions (19):** `intAdeleMap`, `localFormRep`, `baseChange`, `IsStepUnramifiedAt`, `match_1`, `IsLocalRetraction`, `match_1_4`, `match_1_19`, `match_1_25`, `match_1_2`, `match_1_1`, `match_1_2` ...

### `Lib.GaloisRep.BaseChange.BaseChangePlaces`
- **Depends on (2):** `Lib.ClassField.Places.AdeleNorm`, `Lib.GaloisRep.BaseChange.OrbitClassSum`
- **Live Theorems (28):** `adeleMap_pow_finrank_eq_one`, `exists_gal_ne_one`, `s08_z8`, `below_comap`, `adjoinRoot_cm_presentation`, `continuous_baseChangeGf`, `baseChangeGf_mem_Kf`, `baseChangeGf_mem_supportedOn`, `trivialOn_le_localLevel`, `y5`, `eq_1`, `y4` ...
- **Live Definitions (9):** `toCMType`, `CMOver`, `normKer`, `galoisGf`, `IsMatched`, `IsStep`, `baseChangeGf`, `IsMatchingPairAbove`, `placesAbove`

### `Lib.GaloisRep.BaseChange.OrbitClassSum`
- **Depends on (3):** `Lib.Adelic.Adeles.LocalComponents`, `Lib.Adelic.Hecke.ClassMean`, `Lib.GaloisRep.Hilbert90.UnitaryHilbert90`
- **Live Theorems (3):** `exists_isUnit_sub_star`, `s08_y6`, `classSum_card_orbit`
- **Live Definitions (5):** `match_1_5`, `CocyclesSplit`, `IsRootQuotient`, `IsNormRoot`, `IsMatchingPair`

### `Lib.GaloisRep.BaseChange.ParahoricColumns`
- **Depends on (1):** `Lib.LocalGL.Iwahori.HeckeCounts`
- **Live Theorems (5):** `exists_line_orbit_sums`, `exists_coboundary_proIwahori`, `exists_v_entry_eq_one_of_mem_intGL`, `proIwahori_doubleCoset_match`, `map_mem_proIwahori_iff_of_isometry`
- **Live Definitions (4):** `match_1_2`, `match_1_10`, `match_1_6`, `match_1_2`

### `Lib.GaloisRep.BaseChange.WeilDataExtension`
- **Depends on (3):** `Lib.Adelic.Landherr.Landherr`, `Lib.ClassField.Global.Avatars`, `Lib.GaloisRep.BaseChange.BaseChangePlaces`
- **Live Theorems (15):** `isRootQuotient_map`, `instIsStarNormalMatrixValValGeneralLinearGroupMemSubgroupUOfNat`, `eq_1`, `congr_simp`, `hasse_principle_coboundary`, `exists_global_root`, `q3`, `mul`, `twistedNorm_eq_mul`, `existsUnique_isRootQuotient`, `mul`, `adeleMap_galois_descent` ...
- **Live Definitions (6):** `match_1_5`, `match_1_9`, `match_1_5`, `match_1_1`, `match_1_2`, `match_1_2`

### `Lib.GaloisRep.EvenRank.ThetaLift`
- **Depends on (3):** `Lib.GaloisRep.BaseChange.BaseChangeLevel`, `Lib.GaloisRep.BaseChange.ParahoricColumns`, `Lib.Weil.CompactLift.RallisFormula`
- **Live Theorems (6):** `heckeCoset_mem_parahoricEigenspace`, `isRoot_string_of_norm`, `chain_lemma`, `eq_1`, `eq_zero_of_eq_zero_on_spherical`, `j2`
- **Live Definitions (10):** `parahoricEigenspace`, `match_1_19`, `match_1_1`, `match_1_5`, `match_1_9`, `HasRootString`, `match_1_1`, `match_1_3`, `match_1_7`, `match_1_2`

### `Lib.GaloisRep.Hilbert90.TameDescent`
- **Depends on (2):** `Lib.Adelic.Adeles.AdeleIdempotent`, `Lib.General.LinearAlgebra.ValuedMatrix`
- **Live Theorems (18):** `exists_smul_mem_span_fixedPoints`, `s08_j3`, `of_retract`, `eq_1`, `j5`, `isTameAtLevel_gal`, `isTameAtLevel_one`, `j7`, `isProfiniteRing_intAdeles`, `exists_norm`, `iterate_mul_apply`, `s08_j4` ...
- **Live Definitions (8):** `match_1_7`, `match_1_4`, `match_1_1`, `match_1_9`, `match_1_15`, `match_1_1`, `match_1_20`, `match_1_7`

### `Lib.GaloisRep.Hilbert90.UnitaryHilbert90`
- **Depends on (1):** `Lib.GaloisRep.Hilbert90.TameDescent`
- **Live Theorems (3):** `exists_fixed_orthonormal_frame`, `j9`, `uh_v2`
- **Live Definitions (1):** `match_1_1`

### `Lib.GaloisRep.LocalGlobal.LabelCompatibility`
- **Depends on (1):** `Lib.GaloisRep.Main.SphericalAllRanks`
- **Live Theorems (3):** `isLabelledAt`, `hasProductLabel`, `congr_simp`
- **Live Definitions (7):** `HasProductLabel`, `match_1_7`, `match_1_1`, `match_1_5`, `HasParahoricType`, `match_1_20`, `match_1_3`

### `Lib.GaloisRep.LocalGlobal.TypeFrobenius`
- **Depends on (1):** `Lib.Adelic.CuspForms.BaseLevel`
- **Live Theorems (2):** `hecke_eq_frob_on_parahoricEigenspace`, `galRep_of_parahoric_type`
- **Live Definitions (1):** `match_1_1`

### `Lib.GaloisRep.Main.AvatarCompatibility`
- **Depends on (9):** `Lib.ClassField.HeckeL.AutCharLFunction`, `Lib.ClassField.Places.Conjugation`, `Lib.Cohomology.PointClass.GaloisRep`, `Lib.GaloisRep.BaseChange.BaseChangeEigenchar`, `Lib.GaloisRep.WeightCongruence.WeightCongruence`, `Lib.PadicHodge.Crystalline.GoodCriterion`, `Lib.Shimura.IntegralModel.ModelExistence`, `Lib.Shimura.Transfer.PELDataExistence`, `Lib.Weil.DualPair.PairSumNegation`
- **Live Theorems (38):** `local_clauses_of_retract`, `w0`, `eq_1`, `eq_1`, `instStablyUnramSubtypeΩMemIntermediateFieldW1`, `exists_unramified_period`, `continuous_cycCharIn`, `sphericalClause_of_unramified`, `avatar_frob`, `grunwald`, `r5`, `avatarCompatAt_of_stablyUnram` ...
- **Live Definitions (43):** `symmetrise`, `match_1_11`, `match_1_3`, `match_1_1`, `q6`, `match_1_7`, `match_1_5`, `match_1_1`, `match_1_6`, `match_1_4`, `match_1_5`, `match_1_9` ...

### `Lib.GaloisRep.Main.LocalEmbedding`
- **Depends on (3):** `Lib.ClassField.Places.PadicDecomposition`, `Lib.PadicHodge.Crystalline.Defs`, `Lib.Weil.Unramified.SphericalHecke`
- **Live Theorems (4):** `inducesPlace`, `isFrob_iff`, `isWeilPair_zero_iff`, `cyclotomicGp_eq_cycChar`
- **Live Definitions (13):** `IsFiniteTypeAt`, `toOverGp`, `e`, `casesOn`, `HasJumpsAt`, `IsGoodAt`, `decompRep`, `OccursIn`, `PadicPlaceEmbedding`, `GalRep`, `PolyKillsAt`, `JumpsRelAt` ...

### `Lib.GaloisRep.Main.SphericalAllRanks`
- **Depends on (2):** `Lib.GaloisRep.EvenRank.ThetaLift`, `Lib.GaloisRep.Main.AvatarCompatibility`
- **Live Theorems (5):** `v7`, `v5`, `sphericalCompat_std`, `congr_simp`, `v6`
- **Live Definitions (7):** `match_1_1`, `match_1_13`, `match_1_20`, `match_1_6`, `match_1_25`, `match_1_35`, `match_1_19`

### `Lib.GaloisRep.Main.SplitPlaceCount`
- **Depends on (4):** `Lib.ClassField.Chebotarev.FrobeniusFilter`, `Lib.GaloisRep.BaseChange.BaseChangeLevel`, `Lib.GaloisRep.Main.LocalEmbedding`, `Lib.Shimura.HeckeTower.WildType`
- **Live Theorems (4):** `isRoot_of_isRoot_charpoly`, `exists_place_above_ne`, `star_ne`, `eventually_notMem_star_notMem`
- **Live Definitions (2):** `Attached`, `SphericalCompat`

### `Lib.GaloisRep.Pseudocharacter.FibreSum`
- **Depends on (1):** `Lib.General.LinearAlgebra.CommonEigenvectors`
- **Live Theorems (28):** `n5`, `m4`, `s08_m7`, `n3`, `n9`, `eq_1`, `s08_m3`, `det_aeval_neg_eq_prod_roots`, `fs_m6`, `finsum_image_eq_zero_of_fibers`, `t6`, `comp` ...
- **Live Definitions (15):** `match_1_1`, `n1`, `match_1_1`, `s08_m5`, `match_1_3`, `match_1_3`, `HasSemiprimeSpan`, `twistByChar`, `match_1_1`, `intertwiner`, `match_1_5`, `blockDiagonalAlgHom` ...

### `Lib.GaloisRep.WeightCongruence.WeightCongruence`
- **Depends on (2):** `Lib.Adelic.CuspForms.ClassReps`, `Lib.GaloisRep.Main.SplitPlaceCount`
- **Live Theorems (13):** `p8`, `k8_toFun`, `eq_1`, `trace_eq`, `tendsto_charpoly_coeff`, `norm_eq_one_of_continuous`, `eq_1`, `norm_coeff_le_of_mul_monic`, `p7`, `p4`, `p9`, `p6` ...
- **Live Definitions (10):** `k8`, `match_1_1`, `match_1_15`, `p5`, `match_1_13`, `match_1_11`, `match_1_1`, `match_1_5`, `match_1_9`, `s08_k9`

## Lib.General

### `Lib.General.Algebra.AdicRingHomExt`
- **Depends on (1):** `Lib.General.LinearAlgebra.Base`
- **Live Theorems (25):** `exists_pow_sub_mul_eq`, `norm_natCast_eq_one`, `norm_p_eq_inv`, `pow_dvd_of_map`, `ringHom_ext_of_approx`, `instIsAICOfIsAlgClosed`, `smodEq_span_pow_iff_dvd`, `of_surjective`, `exists_eval₂_eq_zero`, `frobPow_apply`, `toFact`, `mem_range_of_isIntegralElem` ...
- **Live Definitions (14):** `PadicPlace`, `toNormedAlgebra`, `PadicIso`, `frobPow`, `IsAIC`, `casesOn`, `match_1_1`, `instPadicFieldPadicAlgCl`, `ιℓ`, `instPadicFieldPadicComplex`, `PadicField`, `ThePrime` ...

### `Lib.General.Algebra.BlockFittingBound`
- **Depends on (3):** `Lib.CM.LocalHeight.IsogenyIntegrality`, `Lib.General.Algebra.FittingDuality`, `Lib.General.Algebra.GeneralisedIndex`
- **Live Theorems (1):** `exists_rows_addVal_det_le`
- **Live Definitions (1):** `match_1_1`

### `Lib.General.Algebra.DepthBounds`
- **Depends on (1):** `Lib.General.Algebra.JetChainRule`
- **Live Theorems (7):** `mono`, `mul`, `mul`, `eq_1`, `exists_monomial_max_norm_coeff`, `mul`, `g5`
- **Live Definitions (4):** `IsLowestTerm`, `IsCarriedBy`, `match_1_1`, `match_1_1`

### `Lib.General.Algebra.FittingDuality`
- **Depends on (1):** `Lib.Adelic.Witt.FrameAction`
- **Live Theorems (42):** `toCharZero`, `toFree`, `comp_mem_obeying`, `relLength_le_of_relations`, `exists_matrix_addVal_det_le_length`, `toFinite`, `eq_1`, `exists_cost_le_relLength`, `sup_smul_top_le`, `isUnit_or_isUnit_of_add_one`, `toIsDiscreteValuationRing`, `g7` ...
- **Live Definitions (18):** `toAlgebra`, `relLength`, `PadicIntegerRing`, `DVR`, `obeying`, `match_1_7`, `match_1_1`, `match_1_1`, `match_1_1`, `match_1_4`, `cocycleRels`, `mapRel` ...

### `Lib.General.Algebra.GeneralisedIndex`
- **Depends on (1):** `Lib.General.Measure.HaarModulus`
- **Live Theorems (7):** `one_le_genIndex`, `det_mem`, `eq_1`, `submoduleIndex_colLattice_intVectors`, `adjugate`, `submoduleIndex_colLattice_div`, `genIndex_star`
- **Live Definitions (0):** _none_

### `Lib.General.Algebra.JetChainRule`
- **Depends on (2):** `Lib.CM.Sigma.PadicSeriesDefs`, `Lib.General.Algebra.ZerosCostDegree`
- **Live Theorems (6):** `jet_subst_linearSeries`, `pderiv_subst`, `constantCoeff_linearSeries`, `isUnit_integer_iff_norm_eq_one`, `map_pderiv`, `mem_range_seriesToCp`
- **Live Definitions (1):** `match_1_1`

### `Lib.General.Algebra.LatticeComplement`
- **Depends on (2):** `Lib.Adelic.Witt.SpaceOperations`, `Lib.General.LinearAlgebra.ExpSurjective`
- **Live Theorems (12):** `isAdelic_Ô`, `exists_isPrimitiveMatrix_mul_fromBlocks`, `ne_zero_and_le_of_dvd`, `jacobi_perp_discriminant`, `genIndex_natCast`, `submoduleIndex_dvd_of_le`, `exists_preimageLattice_eq_colLattice`, `val_inl_apply_coe`, `genIndex_algebraMap`, `isCompact_maxCompact`, `genIndex_det_conj`, `hcongr_4`
- **Live Definitions (5):** `inl`, `maxCompact`, `match_1_1`, `match_1`, `match_1_1`

### `Lib.General.Algebra.TangentNakayama`
- **Depends on (1):** `Lib.General.Analysis.ZpowSum`
- **Live Theorems (1):** `exists_mem_colon_of_tangent`
- **Live Definitions (0):** _none_

### `Lib.General.Algebra.ZerosCostDegree`
- **Depends on (1):** `Lib.General.LinearAlgebra.ColumnLattices`
- **Live Theorems (18):** `fockPairing_mul_X`, `linSubst_eq_bind₁`, `fockPairing_C`, `eq_1`, `jet_monomial`, `linSubst_mul`, `fockPairing_monomial`, `genericMatrixAt_map_evalMat`, `fockPairing_linSubst`, `linSubst_one`, `symPowMatrix_map`, `isHomogeneous_linSubst` ...
- **Live Definitions (43):** `permArray`, `Monomials`, `nablaFam`, `match_1_1`, `nablaBasis`, `rankAt`, `WeylIndex`, `detPow`, `alternant`, `schur`, `weylGram`, `schurDetExp` ...

### `Lib.General.Analysis.FundamentalDomain`
- **Depends on (2):** `Lib.Adelic.QuotientMeasure.PeriodicMean`, `Lib.Adelic.QuotientMeasure.Unimodular`
- **Live Theorems (19):** `average_quotMeasure_eq_quotMean`, `mul_quotMean_translate`, `congr_simp`, `mem_of_forall_eq_one`, `eq_zero_of_forall_eq_one`, `zero_apply`, `tsum_coeff_eq_quotMean`, `periodic`, `quotMean_eq_ite`, `exists_fundDomain_prod`, `norm_eq_one`, `isContPeriodic_mul` ...
- **Live Definitions (3):** `IsDualFamily`, `casesOn`, `match_1_1`

### `Lib.General.Analysis.HolomorphicIntegral`
- **Depends on (1):** `Lib.General.Analysis.OstrowskiTaussky`
- **Live Theorems (11):** `mellin_analytic_on_strip`, `of_analyticAt`, `norm_sub_le_of_holomorphic_bdd`, `strongIntegral_eval`, `hasFDerivAt_mvPolynomial_eval`, `congr_simp`, `analyticAt_of_eventually_differentiable`, `isAnalyticFamily_of_differentiable`, `eventually_differentiableAt_integral`, `analyticAt_integral`, `eq_fderiv_of_double`
- **Live Definitions (5):** `match_1_4`, `match_1_6`, `IsAnalyticFamily`, `match_1_1`, `match_1_1`

### `Lib.General.Analysis.OstrowskiTaussky`
- **Depends on (1):** `Lib.General.LinearAlgebra.Base`
- **Live Theorems (13):** `ostrowski_taussky`, `rep_apply_apply`, `l2_opNorm_single`, `mk_span_eq_iff_dvd_sub`, `map_clm`, `rootCoeffEval_genericSchur_mul_det`, `eq_1`, `eventually_forall_mem`, `norm_apply_le_l2_opNorm`, `l2_opNorm_le_of_apply`, `strongIntegral_apply`, `le_totient_mul_log` ...
- **Live Definitions (6):** `IsOpen`, `strongIntegral`, `match_1_1`, `genericSchur`, `IsOpen`, `rootCoeffEval`

### `Lib.General.Analysis.ZpowSum`
- **Depends on (1):** `Lib.General.LinearAlgebra.Base`
- **Live Theorems (10):** `differentIdeal_eq_span_of_dvd`, `zpow_sum_of_ne_zero`, `abs_discr_eq_rootDiscr_pow`, `rootDiscr_pos`, `eq_1`, `ne_zero_of_differentIdeal_eq_span`, `dvd_differentIdeal_of_mem_sq`, `nullstellensatz_exists_le_ker`, `finrank_eq_two_mul_card_infinitePlace`, `sobolev_chain`
- **Live Definitions (2):** `match_1_1`, `numInfPlaces`

### `Lib.General.Geometry.ConstantFunctions`
- **Depends on (2):** `Lib.General.Algebra.TangentNakayama`, `Lib.Shimura.AbelianScheme.KernelRing`
- **Live Theorems (5):** `hcongr_6`, `le_ker_iff_factors`, `exists_ideal_le_ker_iff_factors`, `hasConstFunctions_of_isPullback`, `exists_hom_of_rel`
- **Live Definitions (4):** `HasConstFunctions`, `match_1_1`, `match_1_1`, `match_1_1`

### `Lib.General.Geometry.Lefschetz`
- **Depends on (2):** `Lib.Shimura.Deformation.DrinfeldLifting`, `Lib.Shimura.TraceFormula.MarkedEqDefinite`
- **Live Theorems (14):** `smoothOfRelativeDimension_baseChange`, `point_comp_proj`, `point_incl`, `instIsReducedLeftSchemeW`, `smooth_of_immersion`, `isClosedImmersion`, `isNullHecke_of_isNullFamily`, `isSeparatingFamily`, `hom_ext`, `congr_simp`, `etale_of_simply_transitive`, `instNonemptyReducedClosure` ...
- **Live Definitions (24):** `match_1_8`, `match_1_13`, `match_1_20`, `match_1_18`, `IsNullHecke`, `match_1_1`, `match_1`, `match_1_3`, `match_1_16`, `match_1_16`, `match_1_18`, `match_1_24` ...

### `Lib.General.Geometry.LocalTerms`
- **Depends on (1):** `Lib.Cohomology.Etale.Functoriality`
- **Live Theorems (5):** `torsor`, `comp_eq`, `onto_geometric`, `eq_C_of_toLaurent_eq`, `fst_surjective_and_kerIdeal_sq`
- **Live Definitions (16):** `moduleCoeff`, `IsGaloisCovering`, `casesOn`, `PointsIn`, `algPoints`, `restrictAlg`, `IsNullFamily`, `algPointsOf`, `instCoeffActionModuleCoeff`, `homOfRingHom`, `specAlg`, `map` ...

### `Lib.General.Geometry.OpenSubfunctors`
- **Depends on (2):** `Lib.Cohomology.Etale.ClosedClasses`, `Lib.Cohomology.Hodge.CupProduct`
- **Live Theorems (24):** `isOpenSub_offDiagonal`, `exists_ideal`, `exists_surjective_point`, `preimage`, `exists_chart`, `isOpenSub`, `isLocallyEverything_of_open_cover`, `map_map_structureMap`, `span_eq_top_of_isUnit`, `injective`, `isOpenSub_fieldLocus`, `map_eq_top_iff_fields` ...
- **Live Definitions (29):** `affineSpace`, `linearOrderIndex`, `fintypeIndex`, `casesOn`, `coordinate`, `IsAffinelyCovered`, `unimodular`, `match_1_1`, `Index`, `ComesFromPoints`, `point`, `IsSepFunctor` ...

### `Lib.General.Geometry.ProperAtlas`
- **Depends on (3):** `Lib.Cohomology.Hodge.HodgeSite`, `Lib.Cohomology.ProperBaseChange.ProperBaseChange`, `Lib.General.Geometry.ConstantFunctions`
- **Live Theorems (6):** `isProperOver_pointsToBase`, `isSepFunctor_algPoints`, `hasAtlas_algPoints`, `isOpenSub_of_landsIn`, `isAffinelyCovered_algPoints`, `exists_finiteType_atlas`
- **Live Definitions (10):** `match_1_2`, `match_1_3`, `match_1_6`, `match_1_5`, `match_1_1`, `match_1_7`, `match_1_1`, `match_1_1`, `match_1_3`, `match_1`

### `Lib.General.Geometry.ReducedClosure`
- **Depends on (1):** `Lib.General.LinearAlgebra.Base`
- **Live Theorems (21):** `pull_transition`, `eq_1`, `eq_1`, `one_transition`, `transition_self`, `exists_reduced_closure`, `landsIn_top`, `transition_trans`, `cover`, `ext`, `comp`, `landsIn_inf` ...
- **Live Definitions (23):** `mul`, `IsRegularOn`, `LandsIn`, `ofSection`, `pull`, `casesOn`, `LineBundle`, `PointFn`, `opens`, `IsSeparatingFamily`, `pull`, `IsDenseFamily` ...

### `Lib.General.Geometry.SerreSaturation`
- **Depends on (2):** `Lib.Shimura.ThetaGroup.ThetaStructure`, `Lib.Shimura.ThetaNormality.NormalGeneration`
- **Live Theorems (2):** `eventually_span_coordSection`, `eventually_mem_formSpan_of_mul_pow`
- **Live Definitions (4):** `match_1_1`, `match_1_12`, `match_1_9`, `match_1_3`

### `Lib.General.Groups.ArtinDefs`
- **Depends on (2):** `Lib.ClassField.HeckeL.EulerProduct`, `Lib.General.Groups.RatModInt`
- **Live Theorems (10):** `exists_hom_abelianLift_eq`, `continuous_iff_isOpen_ker`, `instNonarchimedeanGroup`, `continuous_abelianLift`, `star_locIdele`, `instFactIsOpenKerMultiplicativeQZToHom`, `isOpen_ker`, `mem_of_forall_abelianLift`, `abelianization_ext`, `exists_apply_ne_zero_of_notMem_ker`
- **Live Definitions (5):** `algHeckeChars`, `artinMap`, `ofZModCocycle`, `AlgHeckeChar`, `artinAt`

### `Lib.General.Groups.CentralConvolution`
- **Depends on (1):** `Lib.LocalGL.Green.LabelIdempotents`
- **Live Theorems (2):** `self_adjoint`, `sum_norm_conv_le`
- **Live Definitions (0):** _none_

### `Lib.General.Groups.RatModInt`
- **Depends on (1):** `Lib.ClassField.Places.LocalDefs`
- **Live Theorems (12):** `ofZMod_apply`, `bijective_ofZMod_comp`, `eq_zero_of_forall_hom_eq_zero`, `addOrderOf_mk_inv`, `isAddTorsion`, `expUnit_eq_one_iff`, `exists_extend`, `ofZMod_injective`, `instFiniteAddMonoidHomQZ`, `exists_ofZMod`, `of_isOpen_ker`, `card_hom_QZ`
- **Live Definitions (2):** `ofZMod`, `expUnit`

### `Lib.General.Groups.ValuationPair`
- **Depends on (1):** `Lib.General.LinearAlgebra.Base`
- **Live Theorems (78):** `isClosed_of_entries_eq_one`, `reindex_equiv`, `mem_intGL`, `val_inv_transposeGL`, `map_conjTranspose_mul_mul`, `self_eq_one`, `isValuationPair_valuationSubring`, `val_transposeGL`, `borelSpace`, `norm_eq_one`, `conj_apply`, `form_mul_inv_eq` ...
- **Live Definitions (33):** `USign`, `IsTameAtLevel`, `cutAt`, `transposeGL`, `IsProfiniteRing`, `instMeasurableSpaceMatrix_lib`, `conj`, `ρ`, `β`, `diagGL`, `map`, `match_1_1` ...

### `Lib.General.LinearAlgebra.AdelicRingDefs`
- **Depends on (2):** `Lib.General.Analysis.ZpowSum`, `Lib.General.LinearAlgebra.ExtendColumns`
- **Live Theorems (22):** `mul`, `isInt_transpose`, `exists_generalized_inverse`, `exists_skew_unit`, `smul`, `toIsStarStable`, `exists_norm_neg_one`, `exists_mul_eq_of_col_mem_range`, `isUnit`, `mem_span_unit_iff`, `sub`, `conjTranspose_eq` ...
- **Live Definitions (15):** `match_1_1`, `denomIndex`, `submoduleIndex`, `IsAdelic`, `match_1_1`, `IsHermUnit`, `IsUnimodular`, `casesOn`, `unitaryLevel`, `casesOn`, `preimageLattice`, `colLattice` ...

### `Lib.General.LinearAlgebra.Base`
- **Depends on (0):** _none (leaf)_
- **Live Theorems (30):** `det_succ_row'`, `det_kronecker'`, `instSecondCountableTopologyForallComplexOfFintype_lib`, `det_fromBlocks_zero₂₁'`, `instSecondCountableTopologyComplex_lib`, `one_classical`, `compactSpace`, `isEmpty_iff_isVoid`, `det_classical`, `det_succ_column'`, `of_existsUnique`, `det_succ_column_zero'` ...
- **Live Definitions (8):** `instAddMonoidSubtypeMemAddSubgroup_lib`, `IsVoid`, `instDivisionMonoidSubtypeMemSubgroup_lib`, `instAddZeroClassSubtypeMemAddSubgroup_lib`, `instSubtractionMonoidSubtypeMemAddSubgroup_lib`, `instMulOneClassSubtypeMemSubgroup_lib`, `SubmoduleElem`, `instMonoidSubtypeMemSubgroup_lib`

### `Lib.General.LinearAlgebra.BlockMatrices`
- **Depends on (2):** `Lib.Weil.Construction.PairDefs`, `Lib.Weil.Unramified.SphericalHecke`
- **Live Theorems (10):** `eq_inclMatrix_mul_iff`, `inclMatrix_transpose_mul_self`, `submatrix_mul_of_mem_rangeParabolic`, `extendGL_mul_inclMatrix`, `mem_rangeParabolic_iff`, `mem_stabilizer_col_iff`, `index_rangeParabolic`, `extendGL_spec`, `inclMatrix_transpose_mul`, `map_inclMatrix`
- **Live Definitions (3):** `extendGL`, `rangeParabolic`, `residueDatum`

### `Lib.General.LinearAlgebra.ColumnLattices`
- **Depends on (2):** `Lib.General.LinearAlgebra.AdelicRingDefs`, `Lib.General.LinearAlgebra.PartialDerivComm`
- **Live Theorems (36):** `heckeFun_heckeFun`, `map_heckeFun`, `heckeFun_eq_sum`, `invTransposeGL_mem_intGL`, `eq_1`, `heckeFun_mem`, `splitGram`, `isUnit_det_and_isIntMatrix_inv`, `splitGram_mul`, `isIntMatrix`, `neg`, `isBiInvariant_doubleCoset` ...
- **Live Definitions (8):** `match_1_1`, `IsBiInvariant`, `HasFiniteCosets`, `invTransposeGL`, `match_1_1`, `match_1_1`, `match_1_1`, `liftIntegralFn`

### `Lib.General.LinearAlgebra.CommonEigenvectors`
- **Depends on (1):** `Lib.General.LinearAlgebra.SubmersionZero`
- **Live Theorems (10):** `exists_auerbach`, `exists_ringHom_complex_extend`, `minors_eq_zero_iff`, `exists_eigenvector_of_functional'`, `exists_ringEquiv_extend`, `exists_homogenization`, `exists_words_comb_eq_zero`, `exists_eigencharacter`, `exists_eigenvector_of_commute`, `exists_antitone_of_swap`
- **Live Definitions (6):** `match_1_1`, `FreeInts`, `match_1_1`, `IsTraceNondeg`, `match_1_1`, `match_1_2`

### `Lib.General.LinearAlgebra.ExpSurjective`
- **Depends on (2):** `Lib.DiscreteSeries.Haar.HaarMass`, `Lib.General.Analysis.HolomorphicIntegral`
- **Live Theorems (48):** `weightMinors_transpose`, `neg_sum_abs_le_and_le_sum_abs`, `isAccretive_blockDiagPart_inv_mul`, `blockDiagPart_eq`, `blockDiagPart_mul`, `continuous_diagTorus`, `fderiv_eq_on_blockDiagAlg`, `weightMinors_one`, `diagonal_mem_blockDiagAlg`, `fischer_det_inequality`, `mul`, `weightMinors_ne_zero` ...
- **Live Definitions (1):** `diagTorusK`

### `Lib.General.LinearAlgebra.ExtendColumns`
- **Depends on (1):** `Lib.General.Groups.ValuationPair`
- **Live Theorems (12):** `congr_simp`, `exists_GL_mul_inclMatrix`, `norm_wave`, `eq_1`, `congr_simp`, `mem_agreeWithOneOn`, `kroneckerPi_map`, `kroneckerPi_mul`, `inclMatrix_mulVecLin_injective`, `conj_mem_unitriangular`, `kroneckerPi_one`, `det_eq_one_of_unitriangular`
- **Live Definitions (38):** `levi`, `k₀`, `besselFrame`, `SplitIndex`, `n`, `besselU0`, `fintypeIndex`, `z`, `agreeWithOneOn`, `middleGram`, `k`, `splitGram` ...

### `Lib.General.LinearAlgebra.FramedCoefficient`
- **Depends on (1):** `Lib.DiscreteSeries.Rigidity.KernelFixes`
- **Live Theorems (21):** `measurePreserving_frameEquiv`, `continuous_psiInFrame`, `integral_comp_frameEquiv`, `norm_trace_mul_le`, `trace_star_mul_self_eq_norm_sq`, `exists_lagrange_weights`, `frobenius_norm_mul_of_unitary`, `gram_eq`, `isIdempotentKernel_psiInFrame`, `isAccretive_of_norm_sub_one_lt`, `flenstedJensen_shift_eq_conj`, `trace_mul_logOneAdd` ...
- **Live Definitions (8):** `p`, `psiInFrame`, `logOneAdd`, `intDiagonal`, `frameEquiv`, `SignFrame`, `match_1_1`, `coordProj`

### `Lib.General.LinearAlgebra.HaarUnique`
- **Depends on (1):** `Lib.General.Analysis.OstrowskiTaussky`
- **Live Theorems (16):** `lintegral_eq_det_mul`, `star_dot_self_eq_norm_sq`, `norm_det_sq_le_of_posSemidef`, `isAccretive`, `integral_gauss`, `addHaar_eq_of_integral_eq_one`, `star_dot_self_eq_sum`, `map_mulVec_haar`, `det_ne_zero`, `norm_sq_le_re_star_dot`, `norm_det_le_norm_det_of_posSemidef`, `measurePreserving_flip` ...
- **Live Definitions (3):** `IsAccretive`, `realMeasure`, `match_1_1`

### `Lib.General.LinearAlgebra.HuaIntegral`
- **Depends on (2):** `Lib.General.Groups.ValuationPair`, `Lib.General.LinearAlgebra.HaarUnique`
- **Live Theorems (29):** `lintegral_norm_add_rpow`, `principalMinor_compl`, `instHasGaussianIntegralRealHDivOfNatHPow`, `hua_integral_le`, `principalMinor_one`, `holCoord_eq`, `principalMinor_transpose`, `eq_1`, `norm_principalMinor_le_pow`, `principalMinor_eq_det`, `principalMinor_blockDiagonal`, `principalMinor_fromBlocks` ...
- **Live Definitions (11):** `posProj`, `lowerOp`, `raiseOp`, `heisDeriv`, `holCoord`, `HasGaussianIntegral`, `principalMinor`, `realHeis`, `realVac`, `weilDeriv`, `glOp`

### `Lib.General.LinearAlgebra.PartialDerivComm`
- **Depends on (1):** `Lib.General.LinearAlgebra.Base`
- **Live Theorems (21):** `amitsur_charpoly_mem_of_span`, `finite_quotient_image_of_isCompact`, `pderiv_comm`, `map_mem_levelSpace_of_commute`, `relIndex_ne_zero`, `relIndex_add_measure_inf`, `mem_classAut`, `eq_and_eq_one_of_doubleCoset_rep`, `mem_levelSpace`, `rightRegular_apply_apply`, `hasDerivAt_det`, `measure_inter_eq_inv_relIndex_add` ...
- **Live Definitions (11):** `HasLargeSplit`, `classSum`, `levelSpace`, `match_1_1`, `match_1_1`, `DoubleCosets`, `heckeCoset`, `classAut`, `match_1_3`, `rightRegular`, `heckeFun`

### `Lib.General.LinearAlgebra.PartnerAlgebra`
- **Depends on (2):** `Lib.Adelic.Witt.SpaceOperations`, `Lib.General.Topology.LocalDefs`
- **Live Theorems (17):** `isPrimitiveMatrix_firstCols`, `supp_left`, `exists_firstCols_eq_mul`, `exists_invLastRows_iff_transpose`, `hasLeftInv_invLastRows_transpose`, `isPrimitiveMatrix_iff_mem_intGL`, `invLastRows_mul_firstCols`, `det_fromRows_invLastRows`, `left_mul`, `supp_right`, `exists_firstCols_iff`, `invFirstRows_mul_firstCols` ...
- **Live Definitions (8):** `invLastRows`, `casesOn`, `firstCols`, `match_1_1`, `invFirstRows`, `match_1_1`, `match_1_3`, `IsPartner`

### `Lib.General.LinearAlgebra.SmoothMatrices`
- **Depends on (1):** `Lib.General.LinearAlgebra.CommonEigenvectors`
- **Live Theorems (10):** `mem_rename_range_mul`, `contDiff_matrix_mul`, `contDiff_conjTranspose`, `trace_restrict_ne_zero`, `contDiff_star`, `exists_pow_mul_norm_fourier_le`, `exists_eigenvector_of_trace_identity`, `mul_eq_of_double_count`, `contDiff_matrix_exp`, `exists_contDiff_eventuallyEq`
- **Live Definitions (5):** `IsSampleTotal`, `match_1_1`, `match_1_7`, `match_1_2`, `match_1_1`

### `Lib.General.LinearAlgebra.SubmersionZero`
- **Depends on (1):** `Lib.General.LinearAlgebra.Base`
- **Live Theorems (3):** `eq_zero_of_submersion`, `norm_mulVec_le`, `tensor_eq_zero_of_separating`
- **Live Definitions (0):** _none_

### `Lib.General.LinearAlgebra.ValuedMatrix`
- **Depends on (1):** `Lib.General.Groups.ValuationPair`
- **Live Theorems (13):** `isConj_diagonal_of_isRoot_charpoly`, `sylvester_law_of_inertia`, `isUnit_aeval_iff_isCoprime`, `v_matrix_mul_le`, `mem_intGL_iff_det`, `star_aeval`, `twistedNorm_map_eq_prod`, `charpoly_dvd_charpoly_aeval_comp`, `aeval_semiconj`, `twistedNorm_diagGL`, `map_aeval_matrix`, `commute_conjTranspose_aeval` ...
- **Live Definitions (3):** `match_1_1`, `match_1_1`, `match_1_3`

### `Lib.General.Measure.HaarModulus`
- **Depends on (1):** `Lib.General.LinearAlgebra.ColumnLattices`
- **Live Theorems (14):** `genIndex_eq_inv_distribHaarChar`, `instContinuousConstSMulGeneralLinearGroupForall_lib`, `genIndex_pos`, `measure_le_of_sub_mem`, `measure_le_of_div_mem`, `instContinuousSMulGeneralLinearGroupForall_lib`, `inv_distribHaarChar_eq_relIndex_div`, `map_smul_eq_inv_distribHaarChar_smul`, `map_restrict_haar_eq`, `map_haar_eq_smul_of_semiconj`, `genIndex_det_eq_one`, `distribHaarChar_GL_eq_det` ...
- **Live Definitions (1):** `genIndex`

### `Lib.General.Measure.SubgroupIntegral`
- **Depends on (1):** `Lib.General.LinearAlgebra.PartialDerivComm`
- **Live Theorems (3):** `setIntegral_eq_finsum`, `setIntegral_add_mem`, `setIntegral_char`
- **Live Definitions (15):** `HasAddCutoff`, `vaddAddSubgroupSelf`, `IsCutoff`, `IsAddCutoff`, `qms`, `FixesLeft`, `orbitMeasure`, `addActionAddSubgroupSelf`, `Cocpt`, `mulActionSubgroupSelf`, `HasCutoff`, `Cocpt` ...

### `Lib.General.NumberTheory.Embeddings`
- **Depends on (1):** `Lib.Adelic.Adeles.CoprimeValuation`
- **Live Theorems (4):** `s11_d2`, `s11_p6`, `sum_embeddings_eq_sum_pairs`, `prod_embeddings_eq_prod_pairs`
- **Live Definitions (0):** _none_

### `Lib.General.NumberTheory.FundamentalDomains`
- **Depends on (1):** `Lib.Shimura.Uniformisation.PeriodLattice`
- **Live Theorems (10):** `hcongr_6`, `hcongr_2`, `hcongr_2`, `hcongr_1`, `exists_fundamental_domain_im_skew`, `existsUnique_mul_mem_box`, `exists_fundamental_domain_classLattice`, `hcongr_2`, `hcongr_2`, `hcongr_2`
- **Live Definitions (2):** `match_1_1`, `match_1_1`

### `Lib.General.NumberTheory.LocalProduct`
- **Depends on (2):** `Lib.Adelic.Adeles.AdditiveCharDefs`, `Lib.General.Topology.LocalDefs`
- **Live Theorems (1):** `mem_O_locProd`
- **Live Definitions (2):** `instSemilocalFieldLocProd`, `LocProd`

### `Lib.General.NumberTheory.QuadFieldSplitting`
- **Depends on (2):** `Lib.General.Analysis.ZpowSum`, `Lib.General.NumberTheory.Embeddings`
- **Live Theorems (39):** `q_eq_iff_legendreSym_ne_neg_one`, `exists_q_eq_pow`, `instNeZeroNat`, `congr_simp`, `absNorm_span_eq_mul_star`, `chiK_eq_legendreSym`, `instFactPrimeValNat_lib`, `legendreSym_eq_pow_of_sq_eq_neg`, `eq_map_c₀_pow_iff`, `prime_inert_or_eq_mul`, `totient_mul_totient_le_finrank`, `sqrtNegD_sq` ...
- **Live Definitions (17):** `QuadField`, `instUniqueInfinitePlaceSubtypeComplexMemIntermediateFieldRat`, `PrimeSevenModEight`, `sqrtNegD`, `nonempty_algHom_of_isPrimitiveRoot`, `embOfSqrt`, `sqrtNegDInt`, `chiK`, `match_1_1`, `quadTwist`, `chowlaSelbergConst`, `primeNorm` ...

### `Lib.General.NumberTheory.UpsilonValues`
- **Depends on (2):** `Lib.Adelic.Unitary.CongruenceLevel`, `Lib.ClassField.HeckeCharacter.CharacterDefs`
- **Live Theorems (17):** `upsilon_atUnif_mul_star`, `val_scaleIdele_fst`, `exists_reduction_and_idele_generator`, `toStablyUnram`, `upsilon_eq_prod_mul_of_v_eq`, `isIntegral_traceOne`, `eq_1`, `υ_star`, `self_dual`, `star_j`, `upsilon_toAdele`, `j_ne_zero` ...
- **Live Definitions (9):** `scaleIdele`, `WeilData`, `α`, `υ`, `SplittingChar`, `j`, `toSplittingChar`, `casesOn`, `traceOne`

### `Lib.General.NumberTheory.ZeroSymmetry`
- **Depends on (1):** `Lib.General.Analysis.OstrowskiTaussky`
- **Live Theorems (6):** `classNumber_le`, `exists_isPrimitive_changeLevel_eq`, `LFunction_one_sub_eq_zero`, `prod_euler_factor_ne_zero`, `sum_eq_add_sum_units`, `exists_procyclic_generator`
- **Live Definitions (0):** _none_

### `Lib.General.Topology.LocalDefs`
- **Depends on (2):** `Lib.Adelic.Witt.FrameAction`, `Lib.Weil.GaussSum.LocalHomUnit`
- **Live Theorems (18):** `valPair`, `comp`, `volume_O`, `unif_nilpotent`, `isOpen_O`, `finite`, `ϖ_mem`, `resChar_spec`, `isLocallyConstant_curry`, `toBorelSpace`, `toLocallyCompactSpace`, `toPolishSpace` ...
- **Live Definitions (19):** `schwartzBruhat`, `ResidueRing`, `toTopologicalSpace`, `SemilocalField`, `TameLocalChar`, `match_1_1`, `HasIntegralConductor`, `toCommRing`, `reduction`, `commRing`, `O`, `IsIntegralUnit` ...

## Lib.LocalGL

### `Lib.LocalGL.Green.CuspidalAtScalars`
- **Depends on (2):** `Lib.General.Analysis.OstrowskiTaussky`, `Lib.General.LinearAlgebra.ValuedMatrix`
- **Live Theorems (104):** `p8`, `s11_k9`, `exists_classInner_eq`, `j4`, `z1`, `isIntegral`, `j6`, `r5`, `coeff_groupAlgElem`, `isClassFunction`, `finMean_comp_surjective`, `s11_v3` ...
- **Live Definitions (76):** `match_1_1`, `constOne`, `match_1_31`, `moebius`, `reflectionSum`, `Hall`, `evalGL`, `match_1_1`, `q6`, `charpoly`, `match_1_1`, `instCommRingHall` ...

### `Lib.LocalGL.Green.LabelIdempotents`
- **Depends on (2):** `Lib.Adelic.Witt.SpaceOperations`, `Lib.LocalGL.Green.CuspidalAtScalars`
- **Live Theorems (66):** `s11_x7`, `rankPart_of_descendsTo`, `exists_eq_prod_of_splits`, `instFactPrimeRingChar_lib`, `s11_p9`, `m2`, `b0`, `s11_m0`, `s11_k1`, `scaleRoots`, `one`, `s11_k8` ...
- **Live Definitions (31):** `Q0`, `match_1_1`, `charName`, `match_1_2`, `DescendsOnCoset`, `match_1_5`, `Lift`, `match_1_7`, `match_1_4`, `match_1`, `GalSemidirect`, `HasCommonLift` ...

### `Lib.LocalGL.Iwahori.ExponentOfLabel`
- **Depends on (2):** `Lib.LocalGL.Green.LabelIdempotents`, `Lib.LocalGL.Iwahori.SortedExponents`
- **Live Theorems (8):** `sum_evalGL_prod_eq_zero_iff`, `shintani_lift_labelChar`, `exists_sorted_of_detChar`, `fixed_eq_range_iff_ne_one`, `r0`, `evalGL_detChar`, `lift_detChar`, `b1`
- **Live Definitions (3):** `match_1_5`, `match_1_1`, `match_1_1`

### `Lib.LocalGL.Iwahori.HeckeCounts`
- **Depends on (1):** `Lib.LocalGL.Iwahori.SortedExponents`
- **Live Theorems (11):** `w6`, `s11_k6`, `b3`, `heckeCoset_mulSingle_zero_eq`, `coe_normAbsChar_locField`, `partialHecke_zero_eq_heckeGL`, `apply_partialHecke`, `eq_1`, `s11_v4`, `hecke_dominant_eq_iwahoriDegree_smul`, `s11_y1`
- **Live Definitions (5):** `partialHecke`, `iwahoriDegree`, `match_1_3`, `match_1_17`, `match_1_1`

### `Lib.LocalGL.Iwahori.SortedExponents`
- **Depends on (1):** `Lib.Shimura.IntegralModel.NeatLevel`
- **Live Theorems (24):** `eq_1`, `exists_isExponent`, `z5`, `s11_w9`, `v0`, `r9`, `proIwahori_le_blockParahoric`, `w1`, `coeff_heckePoly`, `b2`, `exists_sorted_of_type`, `mem_blockParahoric` ...
- **Live Definitions (25):** `match_1_8`, `match_1_12`, `match_1_10`, `match_1_25`, `iwahoriDoubleCoset`, `match_1_1`, `match_1_14`, `match_1_24`, `s08_r8`, `match_1_13`, `match_1_21`, `match_1_3` ...

### `Lib.LocalGL.TaylorWiles.AuxPlaceOperators`
- **Depends on (1):** `Lib.LocalGL.TaylorWiles.HeckeAlgebra`
- **Live Theorems (6):** `mem_baseLevel_iff_residueRep_fixed`, `exists_higman_operator`, `commute_heckeAction`, `residueRep_mulSingle`, `residueRep_mem_localOps`, `exists_localOps_aeval_hecke`
- **Live Definitions (8):** `match_1`, `match_1_3`, `s11_x4`, `match_1_3`, `residueRep`, `localOps`, `match_1_1`, `match_3`

### `Lib.LocalGL.TaylorWiles.HeckeAlgebra`
- **Depends on (1):** `Lib.Adelic.CuspForms.BaseLevel`
- **Live Theorems (8):** `formsOfLevel_le_levelSpace`, `formEnd_ext`, `eq_1`, `diagOp_apply`, `formsOfLevel_le_of_eigensystem`, `eventually_isOffLevel`, `isClosed_heckeAlgebra`, `instFiniteDimensionalComplexSubmoduleElemForallGfForallWeylIndexInfinitePlaceFstForallForallNatForallIntFormsFormsOfLevel`
- **Live Definitions (11):** `match_3`, `match_1_2`, `systemAction`, `match_1`, `match_1`, `heckeAlgebra`, `heckeAction`, `diagOp`, `match_1_1`, `instFintypeElemIsotypicEigensystem`, `match_1_1`

### `Lib.LocalGL.TraceFormula.ChangingSigns`
- **Depends on (3):** `Lib.ClassField.Global.CMNorms`, `Lib.GaloisRep.BaseChange.BaseChangePlaces`, `Lib.Shimura.IntegralModel.NeatLevel`
- **Live Theorems (9):** `eval_interpolate_univ_node`, `finite_isSignedFrame_classes`, `eq_1`, `exists_eigenbasis_diag_form`, `roots_eq_map_numberedRoots`, `isRoot_numberedRoots`, `eq_1`, `hcongr_6`, `exists_hasSignType_mul_iff`
- **Live Definitions (7):** `IsEllipticSimilitude`, `match_1_3`, `match_1_8`, `HasSignType`, `match_1_1`, `match_1_31`, `match_1_6`

### `Lib.LocalGL.TraceFormula.TraceComparison`
- **Depends on (4):** `Lib.Adelic.CuspForms.ReproducingKernel`, `Lib.DiscreteSeries.Character.FormalDegree`, `Lib.LocalGL.TraceFormula.ChangingSigns`, `Lib.Weil.Periods.FiniteBesselGroup`
- **Live Theorems (8):** `eq_1`, `irreducible_charpoly_of_local`, `mem_U_one_iff_gram_eq`, `exists_trace_eq`, `frameClass_eq_iff`, `orbitalIntegral_unfold`, `measurable_geometricTerm`, `elliptic_of_integral_ne_zero`
- **Live Definitions (11):** `match_1_5`, `match_1_23`, `match_1_18`, `match_1_5`, `frameClass`, `geometricTerm`, `orbitalIntegral`, `match_1_1`, `match_1_3`, `match_1_19`, `match_1_33`

## Lib.PadicComparison

### `Lib.PadicComparison.Crystalline.PeriodLifting`
- **Depends on (2):** `Lib.Cohomology.ProperBaseChange.ValuativeDensity`, `Lib.PadicHodge.PeriodRings.BdR`
- **Live Theorems (40):** `isSMulRegular_natCast`, `powers_le_comap_powers`, `periodAlg_of_almostCoeff`, `of_dvd_sub_of_pow_dvd`, `exists_eq_of_approx`, `isPeriodRingPair_OC`, `isLocalHom_pdQuotientMk`, `of_mod`, `isDerivedComplete`, `comp_bijective`, `exists_smul_eq_of_push_eq_zero`, `monoidHom_lift_bijective` ...
- **Live Definitions (33):** `match_1_3`, `match_1_6`, `match_1_1`, `match_1_1`, `of`, `match_1_6`, `match_1_5`, `IsDerivedComplete`, `GenericRing`, `Envelope`, `match_1_4`, `rootSystemsAt` ...

### `Lib.PadicComparison.Descent.AlmostAcyclic`
- **Depends on (3):** `Lib.Cohomology.Etale.RelativeChains`, `Lib.General.Geometry.OpenSubfunctors`, `Lib.PadicComparison.Crystalline.PeriodLifting`
- **Live Theorems (24):** `tensorPush_comp`, `isClosedClass`, `transfer`, `exists_faithfullyFlat_padicTest`, `isAcyclicAt_perfectTilt`, `isTorsionFree_of_isReduced`, `exists_cell_over`, `isCover_of_points`, `faithfullyFlat_descent`, `one_tmul_eq_zero_of_tensorPush`, `eq_of_tensorPush_eq`, `hasFlatBaseChange_of_iso_reprBy` ...
- **Live Definitions (20):** `match_1_1`, `match_1_3`, `match_1_1`, `match_1_1`, `match_1_4`, `relFreeAbOfHom`, `match_3`, `perfectAlgAlong`, `match_1_5`, `perfectAlmostCoeff`, `match_1_1`, `match_1_1` ...

### `Lib.PadicComparison.Duality.IntegrationOverLine`
- **Depends on (1):** `Lib.Cohomology.Duality.Contraction`
- **Live Theorems (50):** `map_etaAt_onElements`, `affinePt_eq_map`, `isGood_of_shortExact`, `instHasFlatValuesTateModule`, `isCohomEquiv_tateGen`, `comp_etaClass_eq_zero_of_isUnit`, `congr_simp`, `tateAction_comm`, `line_formula_const`, `mulClass_congr_of_eq_on_zeros`, `isUnit_unimodularRow_affinePt_iff`, `line_formula` ...
- **Live Definitions (56):** `toTheory`, `cupClass`, `HasLineFormula`, `match_1_1`, `Θ`, `I`, `affineChart`, `kummerSeq`, `component`, `IsGood`, `projLineAlong`, `match_1_3` ...

### `Lib.PadicComparison.HodgeTate.GaloisTwist`
- **Depends on (1):** `Lib.PadicComparison.HodgeTate.HodgeTatePairs`
- **Live Theorems (15):** `structMap_twist`, `contractionPow_cup`, `existsUnique_hom`, `exists_hodgeTateMap_eq`, `congr_simp`, `pairRestrictBijective`, `injective_restrictToPairs`, `isSquareZero_toGeneric`, `contractionPow_galTwist`, `hodgeTateMap_cup`, `mulMu_twist`, `hodgeTateMap_map` ...
- **Live Definitions (16):** `match_1_5`, `restrictToPairs`, `galTwist`, `map`, `twistGenericCoeff`, `match_1_1`, `match_1_7`, `twistForms`, `match_1_3`, `cross`, `match_1_3`, `PairRestrictBijective` ...

### `Lib.PadicComparison.HodgeTate.HodgeTatePairs`
- **Depends on (2):** `Lib.Cohomology.Duality.Contraction`, `Lib.PadicComparison.Crystalline.PeriodLifting`
- **Live Theorems (23):** `toCharZero`, `eq_1`, `hasZariskiDescent_genericOver`, `exists_periodAlg_iso_genericAlg`, `proj_mulMu`, `instIsScalarTowerOCPadicComplexGenericRing`, `act_comp_contractionPow`, `mulMu_thickeningProj`, `thickeningProj_mapThickening`, `map_mulMu`, `structMap_coe`, `thetaGeneric_algebraMap_ainf` ...
- **Live Definitions (43):** `contractionCocycle`, `genericTest`, `GenericRing`, `HodgeTatePair`, `match_1_4`, `instCategory`, `instAlgebraPadicComplex_lib`, `toGeneric`, `uniqueLift`, `thetaGeneric`, `wedgePairing`, `genericCoeff` ...

### `Lib.PadicComparison.HodgeTate.HodgeTateVectors`
- **Depends on (4):** `Lib.Cohomology.SmoothBaseChange.SmoothBaseChange`, `Lib.PadicComparison.HodgeTate.GaloisTwist`, `Lib.PadicHodge.Crystalline.RegularityFrobenius`, `Lib.Shimura.AbelianScheme.Specialisation`
- **Live Theorems (39):** `eq_1`, `instFlatAmaxBcris`, `toIsPeriodRingPair`, `span_range_crysComparison_pull_eq_top`, `isBijectiveOn_of_rootSystems`, `isUnit_mu`, `exists_crysPeriodAlgebra`, `exists_hasHodgeTateWeight`, `isLine_rootSystems`, `testToThickening_theta`, `exists_eq_eval`, `exists_cancels_frobPow_locally` ...
- **Live Definitions (35):** `match_1_7`, `match_1_3`, `shift`, `match_1_1`, `periodicSeq`, `match_1_2`, `toAlgebra`, `CrysPeriodAlgebra`, `toTwistAlg`, `match_1_1`, `HasCrysComparison`, `testToThickening` ...

### `Lib.PadicComparison.Primitive.TiltedTheory`
- **Depends on (2):** `Lib.PadicComparison.Descent.AlmostAcyclic`, `Lib.PadicComparison.HodgeTate.HodgeTatePairs`
- **Live Theorems (0):** _none_
- **Live Definitions (7):** `primitiveMap`, `match_3`, `locConstToTilt`, `match_5`, `oFlatLocConst`, `tiltTheory`, `match_1`

## Lib.PadicHodge

### `Lib.PadicHodge.BlochKato.BlochKato`
- **Depends on (1):** `Lib.PadicHodge.WachGamma.KisinModuleDefs`
- **Live Theorems (13):** `jump_tateDual`, `eq_unfold`, `rank_comap_eq_add`, `exists_coboundary_eq_smul`, `eq_1`, `finrank_eq`, `of_cyclotomic_pow`, `fg`, `of_jointly_injective`, `apply_eq_zero_of_cyclotomicGp`, `tensor`, `dual` ...
- **Live Definitions (10):** `match_1_5`, `match_1_2`, `match_1_1`, `match_1_8`, `match_1_1`, `match_1_22`, `match_1_10`, `match_1_3`, `match_1_10`, `match_1_4`

### `Lib.PadicHodge.Comparison.CrystallineLimit`
- **Depends on (1):** `Lib.PadicHodge.WachKisin.CrystallinePeriodMatrix`
- **Live Theorems (8):** `radius_lemma`, `isCrystalline_of_trace_limit`, `exists_finite_groupRing_quotient`, `tau_mul_z_dvd_smul_sub`, `uniform_period_bound`, `tau_mul_z_pow_dvd`, `frobEnd_pow_ainfToBPlus_z`, `frobEnd_pow_ainfToBPlus`
- **Live Definitions (17):** `match_1_1`, `match_1_13`, `match_1_39`, `match_1_44`, `match_1_11`, `groupRingHom`, `match_1_3`, `match_1_35`, `match_1_1`, `match_1_9`, `match_1_1`, `match_1_3` ...

### `Lib.PadicHodge.Crystalline.Defs`
- **Depends on (1):** `Lib.PadicHodge.PeriodRings.BdR`
- **Live Theorems (4):** `isOpen_range`, `isWeilPair_zero_iff`, `eventually_nearOne_apply_eq`, `congr_simp`
- **Live Definitions (26):** `match_3`, `IsPotCrys`, `IsWeilPair`, `χ`, `OverGp`, `toGp`, `GroupOverGp`, `Dpcris`, `HasJumps`, `matrixRep`, `overGp`, `jump` ...

### `Lib.PadicHodge.Crystalline.GoodCriterion`
- **Depends on (1):** `Lib.PadicHodge.Limit.LocalLimit`
- **Live Theorems (6):** `eq_1`, `isGoodAt_iff`, `isCrystalline_of_inertia_fixes`, `eq_1`, `aeval_eq_zero_of_roots`, `of_dvd`
- **Live Definitions (4):** `match_1_1`, `match_1_3`, `match_1_3`, `match_1_1`

### `Lib.PadicHodge.Crystalline.HodgeTateFrame`
- **Depends on (1):** `Lib.PadicHodge.WachKisin.HodgeFrame`
- **Live Theorems (24):** `baseChange_mem_span_fixedPeriods`, `mono`, `isAdmissible_comp_iff`, `top_le_span_fixed`, `inv_mul_apply_of_isHodgeTateFrame`, `isPotCrys`, `tensorAction_tensorAction`, `exists_tate_twist_unit`, `exists_hasJumps`, `isAdmissible_of_one_tmul_mem_span`, `congr_simp`, `baseChangePairing_map` ...
- **Live Definitions (7):** `match_1_1`, `match_1_1`, `periodTensorMap`, `instLinearOrderIdealOb`, `match_1_1`, `baseChangePairing`, `overZp`

### `Lib.PadicHodge.Crystalline.Jumps`
- **Depends on (1):** `Lib.PadicHodge.Crystalline.HodgeTateFrame`
- **Live Theorems (21):** `card_algHom_eq_finrank`, `top_le_span_pullback`, `periodTensorMap_injective`, `jump_twist_cyclotomicGp`, `of_smul`, `instRingHomCompTriplePadicIntPadicComplexAlgebraMapToRingHomAlgHomOfId_lib`, `congr_simp`, `jump_twist_of_period`, `jump_baseChange`, `jump_eq_of_pairing`, `jump_eq_zero_iff`, `hasJumps_of_cyclotomicGp_zpow` ...
- **Live Definitions (14):** `match_1_1`, `match_1_1`, `applyVec`, `PadicRep`, `repMatrix`, `IsCrystallineUpTo`, `instFintypeAlgHomPadicIntPadicComplex_lib`, `coordAction`, `pull`, `Index`, `asSemilinear`, `match_1_1` ...

### `Lib.PadicHodge.Crystalline.RegularityFrobenius`
- **Depends on (4):** `Lib.ClassField.Places.SelmerDefs`, `Lib.GaloisRep.Main.LocalEmbedding`, `Lib.General.NumberTheory.QuadFieldSplitting`, `Lib.PadicHodge.Crystalline.Jumps`
- **Live Theorems (121):** `lifting_the_exponent`, `frobEnd_mem_bicommutant`, `chart_isChartOf`, `of_pairing`, `exists_pow_mul_extendedCoord_eq_add`, `q1`, `q7`, `zTau_dvd_phi_pow_smul`, `frobE_dvd_phi_pow_tau`, `q8`, `mul`, `m9` ...
- **Live Definitions (65):** `differentExp`, `instOverGpSubtypeGMemSubgroupΓ'`, `Γ'`, `snd`, `φ`, `match_1_1`, `match_1_1`, `match_1_1`, `match_1_1`, `match_1_17`, `frobEUnit`, `match_1_1` ...

### `Lib.PadicHodge.Limit.LocalLimit`
- **Depends on (1):** `Lib.PadicHodge.Comparison.CrystallineLimit`
- **Live Theorems (8):** `map_cyclotomicGp_smul`, `nsmul_zmodPowToUnits`, `holdsCorestrictions`, `eq_1`, `index_pPowMultiples`, `continuous_comp`, `ker_reducedCocycle`, `local_clauses_of_trace_limit`
- **Live Definitions (9):** `match_1_6`, `match_1_1`, `reducedCocycle`, `pPowMultiples`, `match_1`, `zmodPowToUnits`, `match_1_12`, `match_1_3`, `match_1_5`

### `Lib.PadicHodge.PeriodRings.Ainf`
- **Depends on (1):** `Lib.PadicHodge.PeriodRings.CpIntegers`
- **Live Theorems (34):** `instPerfectRingOFlat`, `instSMulCommClassPadicIntOfIsScalarTowerOfSMulDistribClassAinf`, `instSMulCommClassPadicIntWittVector_lib`, `instIsAlgClosedCFlat`, `r9`, `instCharPCFlat`, `j1`, `q9`, `instCharPOFlat`, `theta_teichmuller`, `instValuationRingOFlat`, `eq_1` ...
- **Live Definitions (28):** `xi`, `theta`, `OFlat`, `instAlgebraPadicIntWittVector_lib`, `instAlgebraWittVector_lib`, `instAlgebraOFlatCFlat`, `instCommRingOFlat`, `Ainf`, `WittCFlat`, `tau`, `instCommRingWittCFlat`, `epsRoot` ...

### `Lib.PadicHodge.PeriodRings.BdR`
- **Depends on (2):** `Lib.ClassField.Places.CyclotomicCharacter`, `Lib.PadicHodge.PeriodRings.ThetaKernel`
- **Live Theorems (94):** `exists_tPeriod`, `dual`, `instIsScalarTowerPadicIntAinfBPlus`, `dense`, `instIsScalarTowerBdRPlusOfBPlus`, `w7`, `smul_algebraMap_qpBar`, `instSMulDistribClassFrobGalAmaxBPlus`, `w0`, `j8`, `instIsScalarTowerPadicIntAmaxBPlus`, `eq_1` ...
- **Live Definitions (67):** `match_1_5`, `BPlus`, `match_1_1`, `toPadicIntAlgHom`, `match_1_1`, `thetaBdR`, `match_1_3`, `AdicBasis`, `match_1_1`, `match_1_6`, `instAlgebraPadicIntBPlus`, `wittMaxIdeal` ...

### `Lib.PadicHodge.PeriodRings.CpIntegers`
- **Depends on (3):** `Lib.ClassField.Places.ProfiniteGalois`, `Lib.General.Algebra.AdicRingHomExt`, `Lib.General.LinearAlgebra.CommonEigenvectors`
- **Live Theorems (41):** `instValuationRingPreTilt_lib`, `adicMap_algebraMap`, `instIsIsometricSMulGpPadicComplex`, `exists_dvd_pow`, `valuation_intQpBar_lt_one_iff`, `eq_1`, `instSMulDistribClass_lib`, `untilt_tiltMap`, `instFactNotIsUnitOCCast`, `exists_approx`, `pow_dvd_iff`, `evalₐ_adicMap` ...
- **Live Definitions (12):** `actionOfHoms`, `adicMap`, `wittAction`, `extendAction`, `locAction`, `cyclotomicGp`, `intQpBar`, `instMulSemiringActionGpOC`, `OC`, `tiltMap`, `Gp`, `completionAction`

### `Lib.PadicHodge.PeriodRings.ThetaKernel`
- **Depends on (1):** `Lib.PadicHodge.PeriodRings.Ainf`
- **Live Theorems (52):** `v0`, `instFaithfulSMulAinfWittCFlat`, `j9`, `v2`, `q3`, `associated_smul_of_dvd`, `theta_eq_zero_iff_xi_dvd`, `frobEnd_eq_frobenius`, `mem_radical_of_not_isUnit`, `dvd_of_mem_of_constantCoeff_dvd`, `q4`, `r0` ...
- **Live Definitions (3):** `toWittResidue`, `match_1_2`, `match_1_4`

### `Lib.PadicHodge.WachGamma.GaloisOnFrames`
- **Depends on (1):** `Lib.PadicHodge.WachGamma.KisinModuleDefs`
- **Live Theorems (45):** `frobKisinAinf_zero`, `ainfLattice_eq_span_basis`, `pow_smul_gal_sub_mem_span_of_dvd`, `hcongr_8`, `letterProj_mk_mem_ainfLattice`, `hcongr_8`, `phi_pow_smul_letterTeich`, `finrank_wittFq`, `mem_letterPart_iff_mulZeta`, `smul_mem_fracSpan`, `valueAt_frobEUnit_zpow_smul`, `kisinAinf_le_fracSpan` ...
- **Live Definitions (12):** `match_1_1`, `match_1_1`, `match_1_13`, `match_1_1`, `match_1_1`, `match_1_5`, `match_1_9`, `match_1_20`, `match_1_1`, `conjForm`, `basisValues`, `match_1_7`

### `Lib.PadicHodge.WachGamma.KisinModuleDefs`
- **Depends on (1):** `Lib.PadicHodge.Limit.LocalLimit`
- **Live Theorems (41):** `instFiniteLetter`, `instFreePadicIntCarrier`, `module_finite`, `phiInvToBdR_mem_hodgeFil_one_iff`, `modPairing_rho`, `valueField_zero_le`, `inClass`, `galMonoid_smul_mem_hodgeFil`, `frobGroup_smul_smul`, `instSMulCommClassPadicIntAinfWittCFlat`, `mem_saturateBy_of_smul`, `eq_1` ...
- **Live Definitions (81):** `letterPart`, `match_1_10`, `modPairing`, `phiInvToBdR`, `mk`, `addCommGroup`, `instAddCommGroupDiagTensor`, `mulZeta`, `formsOfType`, `valueFieldPoints`, `forms`, `CupBounds` ...

### `Lib.PadicHodge.WachKisin.CrystallinePeriodMatrix`
- **Depends on (1):** `Lib.PadicHodge.Crystalline.RegularityFrobenius`
- **Live Theorems (10):** `y2`, `v1`, `exists_isPeriodMatrix`, `isAdmissible_extensionRep`, `exists_padic_eq_of_frobEnd_fixed`, `jump_extension_le`, `exists_frame`, `congr_simp`, `exists_hodge_basis`, `eventually_eq_pow_smul`
- **Live Definitions (13):** `match_1_1`, `match_1_1`, `match_1_15`, `match_1_1`, `match_1_1`, `match_1_24`, `match_1_3`, `match_1_8`, `match_1_10`, `match_1_3`, `extensionRep`, `match_1_1` ...

### `Lib.PadicHodge.WachKisin.HodgeFrame`
- **Depends on (3):** `Lib.ClassField.Places.FrobeniusOnRoots`, `Lib.ClassField.Places.TameInertia`, `Lib.PadicHodge.Crystalline.Defs`
- **Live Theorems (64):** `instIsAlgebraicPadicIntPadicAlgCl_lib`, `theta_E`, `mem_hodgeTateMaps_of_span`, `nhds_one_le_map_nearOne`, `exists_algHom_lift`, `exists_z_dvd_sub_const`, `instFinitePadicComplexLinearMapToRingHomAlgHomPadicInt_lib`, `exists_sub_mem_of_smul_sub_mem`, `flat_padicInt_of_algebra_padic`, `b9`, `instFinitePadicIntWittFq`, `nearOne_eq_nhds_one` ...
- **Live Definitions (41):** `E`, `f`, `match_1_1`, `FixesThetaZ`, `hodgeFil`, `match_1`, `unitSeries`, `match_1_8`, `match_1_33`, `adicBasis`, `evalOnBasis`, `match_1_8` ...

## Lib.Shimura

### `Lib.Shimura.AbelianScheme.KernelRing`
- **Depends on (1):** `Lib.General.Geometry.ReducedClosure`
- **Live Theorems (119):** `le_of_cover`, `map_id`, `exists_hom_projSpace`, `ofSection_eq`, `exists_isPullback_SpecMap`, `picClass_pow`, `isAffineOpen_chart`, `mono`, `eq_1`, `isPullback`, `pull_iff`, `mono` ...
- **Live Definitions (44):** `match_1_1`, `ModuleObj`, `map`, `IsLinearSystem`, `atPoint`, `AddObj`, `picClass`, `match_1_1`, `pairing`, `pow`, `match_1_1`, `specOver` ...

### `Lib.Shimura.AbelianScheme.Specialisation`
- **Depends on (1):** `Lib.Shimura.Uniformisation.HolomorphicFamily`
- **Live Theorems (14):** `stalkMap_injective_of_flat`, `exists_map_of_coords`, `countable_sections`, `of_fibres`, `hom_ext`, `surjective`, `pointFn_ext`, `instFlatFromSpecStalk_lib`, `of_chart`, `exists_generic_member`, `exists_point_over`, `exists_countable_residue_point` ...
- **Live Definitions (12):** `match_1_5`, `match_1_11`, `match_1_13`, `match_1_9`, `match_1_1`, `match_1_1`, `match_1_1`, `match_1_7`, `match_1_1`, `match_1_3`, `AllSpecializeTo`, `match_1_1`

### `Lib.Shimura.AbelianScheme.ThetaFamily`
- **Depends on (2):** `Lib.Shimura.Uniformisation.PeriodLattice`, `Lib.Shimura.Uniformisation.UniformisationExists`
- **Live Theorems (32):** `pairing_pow_smul_adjoint`, `exists_isTranslationLift`, `exists_isPullbackAlong`, `eta_eq`, `card_torsion`, `comp_toFamily`, `class_laws`, `lineBundle_pow_eq_pull`, `linear_ext`, `congr_simp`, `relIndex_comap_lattice`, `isGroupBaseChange` ...
- **Live Definitions (24):** `IsPullbackAlong`, `lineBundle`, `instIsAbelianSchemeGroupScheme`, `groupScheme`, `instModuleObjRingOfIntegersGroupScheme`, `ThetaObject`, `match_1_4`, `instAddObjGroupScheme`, `match_1_6`, `baseHom`, `ThetaFamily`, `match_1_2` ...

### `Lib.Shimura.ComplexTheta.CanonicalMultiplier`
- **Depends on (1):** `Lib.Shimura.Uniformisation.LieExponential`
- **Live Theorems (5):** `thetaShift_prod`, `mem_thetaSpace_iff_normalizedShift`, `isAppellHumbert_canonicalMultiplier`, `normalizedShift_normalizedShift`, `eq_1`
- **Live Definitions (2):** `canonicalMultiplier`, `normalizedShift`

### `Lib.Shimura.ComplexTheta.PeriodVanishing`
- **Depends on (2):** `Lib.SiegelWeil.SingularForms.SingularForms`, `Lib.Weil.DualPair.FourierCoefficient`
- **Live Theorems (1):** `period_eq_zero`
- **Live Definitions (7):** `match_1_18`, `match_1_3`, `match_1_7`, `match_1_11`, `match_1_9`, `match_1_14`, `match_1_5`

### `Lib.Shimura.ComplexTheta.ThetaDimension`
- **Depends on (3):** `Lib.Adelic.Adeles.AdditiveCharDefs`, `Lib.General.Analysis.FundamentalDomain`, `Lib.Shimura.Uniformisation.LieExponential`
- **Live Theorems (22):** `schur_lemma`, `eq_exp_of_ne_zero`, `instCompactSpaceQuotientAddSubgroupToAddSubgroupInt_lib`, `congr_simp`, `exists_nsmul_mem_of_mem_dualLattice`, `exists_factor_of_automorphy`, `eventually_add_neg`, `finrank_sq_eq_relIndex`, `hcongr_6`, `poincareSeries_spec`, `exists_theta_ne_zero`, `thetaSpace_le_of_thetaShift_mem` ...
- **Live Definitions (7):** `match_1_5`, `match_1`, `match_1_16`, `match_1_1`, `match_1_7`, `match_1_3`, `match_1_1`

### `Lib.Shimura.Deformation.DrinfeldLifting`
- **Depends on (1):** `Lib.Shimura.Extension.ArcExtension`
- **Live Theorems (16):** `eq_1`, `comp_absFrobenius`, `exists_param_pow_card_eq_zero`, `absFrobenius_comm`, `exists_ker_parameter`, `ringChar_smul_and_smul_eq_zero`, `picClass_pull_absFrobenius`, `ker_factors_of_torsionPoint`, `drinfeld_lift`, `natCast_eq_zero_of_over_charP`, `exists_lie_line`, `isGoodAt_ker_spec` ...
- **Live Definitions (13):** `match_1_1`, `match_1_1`, `absFrobenius`, `match_1_1`, `match_1_4`, `placeTorsion`, `match_1_3`, `match_1`, `placeTorsionMap`, `AgreeModEps`, `match_1_17`, `match_1_3` ...

### `Lib.Shimura.Eigenspace.EigenQuotient`
- **Depends on (1):** `Lib.PadicHodge.Comparison.CrystallineLimit`
- **Live Theorems (4):** `exists_word_kill_of_jump_eq_zero`, `isCrystalline`, `exists_isEigenQuotient`, `isKilledBy`
- **Live Definitions (6):** `match_1_1`, `match_1_3`, `match_1_1`, `match_1_5`, `match_1_1`, `IsEigenQuotient`

### `Lib.Shimura.Extension.ArcExtension`
- **Depends on (2):** `Lib.Shimura.AbelianScheme.ThetaFamily`, `Lib.Shimura.GoodReduction.ThetaOrthogonality`
- **Live Theorems (20):** `pow`, `exists_section_of_hasThetaCoords`, `mul`, `eq_1`, `exists_theta_evaluation`, `atGeneric_add`, `riemannForm_eq_of_isFrame`, `pull_translate`, `exists_sections_of_translation_stable`, `eq_1`, `obj_isThetaStructure`, `lift_commutator_iff_weil_pairing` ...
- **Live Definitions (11):** `match_1_77`, `match_1_1`, `match_1_1`, `match_1_8`, `match_1_1`, `match_1_1`, `match_1_4`, `match_1_1`, `match_1_88`, `IsRigid`, `match_1_75`

### `Lib.Shimura.GoodReduction.ThetaOrthogonality`
- **Depends on (1):** `Lib.CM.Sigma.SigmaFunction`
- **Live Theorems (30):** `val_eq_one`, `finite_order`, `exists_proportional_orbit_lattice`, `sizeAt_pow`, `valuation_exp_riemannForm`, `finite_range_nsmul_torsion`, `size_le_iSup`, `sizeAt_mul`, `of_isPosRiemann_sub`, `sum_shift_mul_shift`, `nsmul`, `eq_zero_of_small_mesh` ...
- **Live Definitions (21):** `HasGoodReduction`, `match_1_1`, `HasMultiplicativeNorm`, `match_1_1`, `casesOn`, `HasShiftBound`, `match_1_13`, `casesOn`, `match_1_1`, `match_1_1`, `casesOn`, `match_1_1` ...

### `Lib.Shimura.HeckeTower.WildType`
- **Depends on (1):** `Lib.Shimura.Uniformisation.RiemannFormAdelic`
- **Live Theorems (23):** `isOpen_comap_conjAtSplit`, `heckeIsogeny_mem_GUPlus`, `centralScalar_mem_GU`, `asAlgebraHom_tau`, `tau_mem_spanOn`, `mem_heckeAlgebra`, `commute_scalar_GL`, `exists_isCuspidalType`, `conj_conjAtSplit`, `exists_commuting_tau_ops`, `mem_levelGU_of_local`, `mem_levelSpace_conjAtSplit` ...
- **Live Definitions (11):** `match_1_3`, `match_1_1`, `entryConj`, `match_1_3`, `match_1_4`, `tauHecke`, `match_1_1`, `match_1_1`, `match_1_5`, `match_1_1`, `match_1_1`

### `Lib.Shimura.IntegralModel.ModelExistence`
- **Depends on (2):** `Lib.General.Geometry.Lefschetz`, `Lib.Shimura.Uniformisation.LiftedIsogenies`
- **Live Theorems (97):** `eq_1`, `instHasProjEmbeddingHomSchemeFibrePower`, `isRigid_pullback`, `action_injective`, `holomorphicAt_point`, `holomorphic`, `nsmul`, `card_mulKernel`, `point_surjective`, `instHasLimitDiscreteOverScheme_lib`, `exists_ball_family`, `dense` ...
- **Live Definitions (86):** `match_1_3`, `match_1_3`, `match_1_3`, `match_1_56`, `positiveBall`, `match_1_5`, `match_1_7`, `match_1_54`, `match_1_1`, `IsHermitianAction`, `model`, `match_1_21` ...

### `Lib.Shimura.IntegralModel.NeatLevel`
- **Depends on (6):** `Lib.Adelic.Adeles.NormAbsValue`, `Lib.Adelic.Adeles.OneSidedPoisson`, `Lib.Adelic.Reduction.MahlerForms`, `Lib.General.NumberTheory.QuadFieldSplitting`, `Lib.Shimura.Uniformisation.Frames`, `Lib.Weil.Unramified.SphericalHecke`
- **Live Theorems (23):** `exists_mem_of_cosetFn_ne_zero`, `eq_1`, `isScalarFrame_inv_one`, `toFact`, `single_one_mem_levelSpace`, `eq_one_of_congr_large_norm`, `classAut_eq_bot`, `mem_GUPlus_of_mem_levelGU`, `eq_one_of_mem_levelGU`, `congr_simp`, `eq_1`, `unique` ...
- **Live Definitions (38):** `cosetSum`, `IsSplitPrimeToDisc`, `SafePlace`, `lieRoots`, `numberedRoots`, `heckeIsogeny`, `heckeCosetFn`, `levelGU`, `match_1_1`, `match_1`, `IsCuspidalType`, `IsSafe` ...

### `Lib.Shimura.ThetaGroup.ThetaStructure`
- **Depends on (3):** `Lib.Cohomology.Etale.TestRings`, `Lib.General.Geometry.ConstantFunctions`, `Lib.Shimura.AbelianScheme.Specialisation`
- **Live Theorems (38):** `pairing_nsmul_left`, `atPoint_section`, `congr_simp`, `exists_isSectionLift_coordSection`, `eq_1`, `coordSection_eq_of_mem`, `exists_isTranslationLift_iff`, `sum_sq_eq_zero`, `H0_ext`, `pull_nsmul_eq_sq_smul`, `isSectionLift_pullSections`, `pullSections_apply_coe` ...
- **Live Definitions (14):** `match_1_1`, `IsPullbackVia`, `match_1_1`, `IsThetaStructure`, `casesOn`, `match_1_1`, `match_1_1`, `IsSectionLift`, `match_1_1`, `instIsAbelianSchemeObjOverSchemePullback`, `IsTranslationLift`, `pullSections` ...

### `Lib.Shimura.ThetaNormality.NormalGeneration`
- **Depends on (2):** `Lib.General.Geometry.ReducedClosure`, `Lib.Shimura.GoodReduction.ThetaOrthogonality`
- **Live Theorems (18):** `thetaNorm_smul`, `congr_simp`, `exists_eq_smul_normBall`, `exists_smul_thetaNorm_eq`, `mem_normBall`, `exists_arc`, `thetaNorm_pow`, `isProper_pi`, `mem_of_mem_normBall`, `pow`, `normBall_pow_pow`, `thetaNorm_zero` ...
- **Live Definitions (11):** `formSpan`, `match_1_2`, `match_1_13`, `IsIntegralCoords`, `match_1_8`, `match_1_9`, `match_1_3`, `match_1_6`, `match_1_1`, `normBall`, `match_1_11`

### `Lib.Shimura.ThetaNormality.RiemannRelation`
- **Depends on (2):** `Lib.Shimura.ThetaNormality.NormalGeneration`, `Lib.Shimura.Uniformisation.RiemannFormAdelic`
- **Live Theorems (55):** `adjoint`, `bicharacter_neg_eq_swap`, `exists_std_equiv`, `riemannForm_intAction_rescaledBeta`, `riemann_relation`, `eq_1`, `isSeparatingFamily_stalk`, `isAppellHumbert_of_le`, `prod`, `exists_flat_closure`, `frameTorsionClass_ratLift`, `isAppellHumbert_periodLattice` ...
- **Live Definitions (39):** `bicharacter`, `rescaledBeta`, `exists_thetaSpace_lagrangian_le_span`, `match_1_1`, `match_1_2`, `thetaProduct`, `match_1_3`, `IsCutOutAt`, `ratLift`, `latticeOver`, `periodPoint`, `IsRiemannTuple` ...

### `Lib.Shimura.TraceFormula.MarkedEqDefinite`
- **Depends on (3):** `Lib.GaloisRep.Pseudocharacter.FibreSum`, `Lib.LocalGL.TraceFormula.ChangingSigns`, `Lib.Shimura.HeckeTower.WildType`
- **Live Theorems (16):** `finsum_orbits_eq_zero_of_blocks`, `congr_eq_1`, `hcongr_7`, `heckeCosetFn_conj`, `eq_1`, `isReflection_eigenReflection`, `hcongr_4`, `sum_countTerm_marked_eq_definite`, `ratConj_eigenReflection`, `countTerm_mk`, `mem_GUPlus_of_ne_zero`, `finsum_countTerm_eq_sum` ...
- **Live Definitions (11):** `match_1_18`, `match_1_22`, `match_1_1`, `match_1_5`, `match_1_2`, `match_1_10`, `match_1_2`, `match_1_1`, `definiteForms`, `rep`, `match_1_4`

### `Lib.Shimura.Transfer.PELDataExistence`
- **Depends on (4):** `Lib.Adelic.CuspForms.WeightParameter`, `Lib.GaloisRep.Main.SplitPlaceCount`, `Lib.General.Geometry.Lefschetz`, `Lib.LocalGL.Iwahori.ExponentOfLabel`
- **Live Theorems (8):** `exists_test_function`, `det_zpow_add`, `exists_occursInWeight`, `trace_weylRep`, `isCuspidalType`, `places`, `exists_local_hecke_element`, `exists_pel`
- **Live Definitions (16):** `match_1_43`, `match_1_33`, `match_1_1`, `match_1_3`, `match_1_31`, `match_1_5`, `IsTestVector`, `match_1_19`, `match_1_31`, `match_1_25`, `casesOn`, `match_1_7` ...

### `Lib.Shimura.Uniformisation.AppellHumbert`
- **Depends on (2):** `Lib.General.Geometry.SerreSaturation`, `Lib.Shimura.AbelianScheme.ThetaFamily`
- **Live Theorems (1):** `appell_humbert`
- **Live Definitions (6):** `match_1_15`, `match_1_3`, `match_1_17`, `match_1_12`, `match_1_1`, `match_1_62`

### `Lib.Shimura.Uniformisation.Frames`
- **Depends on (2):** `Lib.Adelic.Adeles.AdeleIdempotent`, `Lib.General.LinearAlgebra.ValuedMatrix`
- **Live Theorems (7):** `congr_simp`, `congr_simp`, `toNontrivial`, `mul`, `mul_iff`, `conj_iff`, `conj`
- **Live Definitions (23):** `match_1_1`, `IsReflection`, `match_1_1`, `IsScalarFrame`, `IsSignedFrameFor`, `toCMType`, `IsSignedFrame`, `match_1_1`, `v₀`, `GUPlus`, `IsFrameFor`, `AdelicTorsion` ...

### `Lib.Shimura.Uniformisation.HolomorphicFamily`
- **Depends on (5):** `Lib.Adelic.Adeles.AdditiveCharBasic`, `Lib.General.LinearAlgebra.CommonEigenvectors`, `Lib.Shimura.AbelianScheme.KernelRing`, `Lib.Shimura.ComplexTheta.CanonicalMultiplier`, `Lib.Shimura.Uniformisation.Frames`
- **Live Theorems (86):** `precomp`, `isJet_comp_iff`, `smul`, `exists_isAffineOpen_landsIn`, `exists_isLieChart`, `exists_isEtaleChart`, `isFirstOrderConst_iff`, `degree_spec`, `smul_id_comp`, `pointEquiv_apply`, `eq_zero_of_tangentCoords`, `hasSignature_iff` ...
- **Live Definitions (69):** `L`, `instFintypeElemFinsuppNatPreimageCoeAddMonoidHomDegreeSingletonSet_lib`, `IsSqZeroExt`, `HasClassLaws`, `Index`, `r`, `match_1_1`, `ComplexPoint`, `levelTorsion`, `HasPadding`, `imageMod`, `instValuativeArcComplex` ...

### `Lib.Shimura.Uniformisation.LieExponential`
- **Depends on (1):** `Lib.General.Analysis.HolomorphicIntegral`
- **Live Theorems (45):** `sub_eq_riemannForm`, `of_riemannForm_eq`, `isAppellHumbert_iff`, `toDiscreteTopology`, `le_dualLattice`, `add`, `re_symm`, `eq_zero_of_exp_eq_one`, `neg`, `thetaShift_mem`, `thetaShift_mul`, `ne_zero` ...
- **Live Definitions (26):** `IsPosRiemann`, `IsFullRankLattice`, `FinComplexSpace`, `toNormedSpace`, `instFinComplexSpaceForallOfFintype`, `casesOn`, `poincareSeries`, `instFinComplexSpaceComplex`, `riemannForm`, `RealComplexForm`, `match_1_18`, `toNormedAddCommGroup` ...

### `Lib.Shimura.Uniformisation.LiftedIsogenies`
- **Depends on (3):** `Lib.Shimura.Deformation.DrinfeldLifting`, `Lib.Shimura.ThetaNormality.RiemannRelation`, `Lib.Shimura.Uniformisation.AppellHumbert`
- **Live Theorems (29):** `exists_model_over_arc`, `exists_isTranslationLift_of_dualLattice`, `hasThetaCoords`, `form_const`, `exMatTC`, `eq_of_hom`, `torsionPoint_comp`, `multiplier_eq_canonicalMultiplier`, `exists_analytic_thetaCoord`, `lattice_eq`, `analyticAt`, `level_eq` ...
- **Live Definitions (22):** `π`, `match_1_2`, `U`, `match_1_24`, `match_1_9`, `match_1_49`, `match_1_27`, `match_1_1`, `frame`, `torus`, `match_1_1`, `fullStructure` ...

### `Lib.Shimura.Uniformisation.PeriodLattice`
- **Depends on (4):** `Lib.Adelic.Adeles.MatrixApprox`, `Lib.Adelic.Unitary.SpaceBasic`, `Lib.Shimura.ComplexTheta.CanonicalMultiplier`, `Lib.Shimura.Uniformisation.Frames`
- **Live Theorems (28):** `torsionClass_induction`, `toRealVectors_injective`, `mem_classLattice`, `torsionClass_eq_iff`, `drTRV`, `instDiscreteTopologySubmoduleElemIntClassLatticeBotAddSubgroupAdelicTorsion`, `isSignedFrame`, `realVecAction_toRealVectors`, `toRealVectors_apply`, `instIsZLatticeRealClassLattice`, `frameTorsionClass_apply`, `denseRange_frameCoords` ...
- **Live Definitions (22):** `P`, `noConfusion`, `ModuliPoint`, `RealVectors`, `casesOn`, `match_1_1`, `reflection`, `casesOn`, `act`, `realVecAction`, `frameLattice`, `match_1` ...

### `Lib.Shimura.Uniformisation.RiemannFormAdelic`
- **Depends on (3):** `Lib.General.Geometry.LocalTerms`, `Lib.Shimura.AbelianScheme.ThetaFamily`, `Lib.Shimura.IntegralModel.NeatLevel`
- **Live Theorems (25):** `finrank_eq_abelianDim`, `eventually_translate`, `deck_comp_leg`, `congruence`, `smooth`, `tangent`, `projective`, `covering`, `isPosRiemann`, `point_eq_iff`, `isFrameFor`, `one_mem` ...
- **Live Definitions (18):** `BallFibre`, `leg`, `deck`, `Q`, `B`, `β`, `d`, `PeriodMap`, `W`, `Δ`, `BallBase`, `m` ...

### `Lib.Shimura.Uniformisation.UniformisationExists`
- **Depends on (1):** `Lib.Shimura.ThetaGroup.ThetaStructure`
- **Live Theorems (11):** `instGeometricallyReducedOfSmooth_lib`, `neUnif`, `pairing_eq_of_fpqc_cover`, `isReduced_of_etale`, `exHolC`, `congr_simp`, `contCP`, `section_eq_zero_of_torsion`, `instIsIntegralLeftSchemeDiscretePUnitOfIsAlgClosedOfIsAbelianScheme`, `eqPZS`, `cpCP`
- **Live Definitions (8):** `match_1_6`, `match_1_1`, `match_1_1`, `match_1_3`, `match_1`, `match_1_3`, `match_1_1`, `instTopologicalSpaceComplexPoint`

## Lib.SiegelWeil

### `Lib.SiegelWeil.Formula.SiegelWeilFormula`
- **Depends on (5):** `Lib.SiegelWeil.Formula.ZeroTermHeight`, `Lib.Weil.DualPair.DatumLevel`, `Lib.Weil.Lift.Edge`, `Lib.Weil.MixedModel.EquivariantCoefficients`, `Lib.Weil.Unramified.UniformiserScalar`
- **Live Theorems (26):** `exSS`, `formRep_formLift_of_eq_smul`, `apply_locFullIdele`, `sum_heckePolyCoeff_smul_pairWeil`, `det_maxCompactAt_eq_one`, `siegel_weil`, `exSumZt`, `hecke_transfer_of_equivariant`, `eqZLtZt`, `formRep_formLift`, `inner_formLift_adjoint`, `isSphericalWith_formLift` ...
- **Live Definitions (18):** `match_1_9`, `match_1_1`, `match_1_8`, `match_1_3`, `match_1_1`, `match_1_1`, `match_1_3`, `match_1_5`, `conjForm`, `match_1_7`, `match_1_3`, `match_1_5` ...

### `Lib.SiegelWeil.Formula.ZeroTermHeight`
- **Depends on (1):** `Lib.Weil.DualPair.ThetaIntegralLaws`
- **Live Theorems (14):** `exZtNT`, `ztIso`, `nztPM`, `sourceTerm_zero`, `thNT`, `exDecO`, `exLagEq`, `normalisedTorus_zero`, `eq_of_le`, `exIsoO`, `nztVP`, `ztLag` ...
- **Live Definitions (14):** `match_1_3`, `zeroTerm`, `lagrangian`, `match_1_1`, `match_1`, `sw`, `match_1_1`, `match_1_2`, `cS`, `Lagrangian`, `mV`, `CompleteSplitting` ...

### `Lib.SiegelWeil.Mass.TorusMajorant`
- **Depends on (3):** `Lib.Adelic.Adeles.OneSidedPoisson`, `Lib.General.Algebra.LatticeComplement`, `Lib.Weil.Construction.FiniteVacuum`
- **Live Theorems (13):** `lintegral_gauss_sum_le_idealZeta`, `volume_codifferent`, `instDiscreteTopologySubtypeUnits𝔸MemSubgroupPAU`, `eq_1`, `isOpen_codifferent`, `isCompact_codifferent`, `instIsAddHaarMeasureSubtype𝔸fMemAddSubgroupSelfAdjointVolume`, `piUnits_val_apply_ne_zero`, `coeSL`, `lintegral_le_idealZeta_mul`, `integrable_prod_inv_one_add_log_sq`, `le_two_of_pow_le_ofReal` ...
- **Live Definitions (4):** `pAU`, `idealZeta`, `codifferent`, `instMeasureSpaceSubtype𝔸fMemAddSubgroupSelfAdjoint`

### `Lib.SiegelWeil.OneVector.OneVector`
- **Depends on (2):** `Lib.Analytic.Landau.PolarLandau`, `Lib.SiegelWeil.Formula.SiegelWeilFormula`
- **Live Theorems (3):** `eq_1`, `intFC`, `classSum_norm_eq`
- **Live Definitions (2):** `match_1_1`, `match_1_40`

### `Lib.SiegelWeil.RallisInner.SharpData`
- **Depends on (5):** `Lib.DiscreteSeries.CuspKernel.BesselSchurBound`, `Lib.SiegelWeil.Formula.SiegelWeilFormula`, `Lib.Weil.DualPair.Flip`, `Lib.Weil.Lift.Staircase`, `Lib.Weil.Periods.DegreeOfT`
- **Live Theorems (33):** `opLL`, `inner_product_formula`, `exists_hasSum_vacuumCoeff_at_place`, `form_mem_rapidFunctions`, `ztGS`, `eq_1`, `exGrEq`, `exists_lift_eq_realConv`, `exMKF`, `isEdgeFamily_of_paramsCorrespond`, `clean`, `pairWeil_modDatum_single` ...
- **Live Definitions (23):** `weilMatrixCoeff`, `IsClean`, `match_1_3`, `IsEdgeFamily`, `cosetRep`, `match_1_6`, `partialIntegral`, `match_1_8`, `match_1_1`, `dD`, `flipScalar`, `cosetTerm` ...

### `Lib.SiegelWeil.SingularForms.AdaptedHom`
- **Depends on (2):** `Lib.SiegelWeil.Mass.TorusMajorant`, `Lib.Weil.DualPair.PairSplitting`
- **Live Theorems (19):** `exCpRE`, `mulRC`, `continuous_centreCoeff`, `iwWitt`, `kronecker`, `centreCoeff_sub`, `eq_1`, `mapCSA`, `continuous_radicalCentre`, `sourceTerm_eq_adapted_mixedTerm`, `isAdapted_homSource`, `radicalCentre_mem` ...
- **Live Definitions (10):** `match_1_1`, `IsAutFunction`, `centreCoeff`, `radicalCentre`, `match_1_1`, `match_1_1`, `match_1_2`, `match_1_1`, `adaptedHomBasis`, `match_1_6`

### `Lib.SiegelWeil.SingularForms.SingularForms`
- **Depends on (2):** `Lib.SiegelWeil.SingularForms.AdaptedHom`, `Lib.Weil.DualPair.PairSumNegation`
- **Live Theorems (24):** `icpCC`, `ccCC`, `freitag`, `ccRC`, `eq_1`, `mat_closurePart`, `instIsBaseAdaptedSymm`, `cpRE`, `symm_adelic`, `rcEq`, `instIsBaseAdaptedSumComp`, `exists_isBaseAdapted_reindex` ...
- **Live Definitions (10):** `RadicalInvariant`, `bCC`, `match_1_5`, `sh`, `closureIntegers`, `match_1_3`, `invDifferentIdele`, `match_1_8`, `closurePart`, `siegelBracket`

### `Lib.SiegelWeil.StrongApproximation.EqualRankConstant`
- **Depends on (1):** `Lib.SiegelWeil.SingularForms.SingularForms`
- **Live Theorems (2):** `apply_eq_apply_one`, `eq_1`
- **Live Definitions (5):** `match_1_1`, `match_1_3`, `match_1_9`, `match_1_14`, `match_1_11`

### `Lib.SiegelWeil.Tower.LargeSideConstantTerm`
- **Depends on (1):** `Lib.Weil.MixedModel.EquivariantCoefficients`
- **Live Theorems (19):** `lValueProdInt_pos`, `hsCT`, `integral_thetaIntegral_lineRadical`, `eq_1`, `eq_1`, `exLTLD`, `instLocallyCompactSpaceSubtypeGMemSubgroupMaxCompact`, `congr_simp`, `eq_1`, `eq_1`, `ctInt`, `constTermAt_smul_k` ...
- **Live Definitions (17):** `match_1_37`, `match_1_21`, `match_1_33`, `constTermAt`, `match_1_28`, `match_1_27`, `match_1_1`, `lValueProdInt`, `match_1_35`, `lValueProd`, `match_1_23`, `match_1_31` ...

## Lib.Weil

### `Lib.Weil.CompactLift.BranchingPeriod`
- **Depends on (3):** `Lib.Adelic.CuspForms.AlgebraicForms`, `Lib.General.Algebra.JetChainRule`, `Lib.Weil.DualPair.DatumLevel`
- **Live Theorems (15):** `dotProduct_schurJet_mulVec`, `map_schurJet`, `coe_map_conj_inv_eq_transpose`, `jet_rename`, `pairWeilFinite_apply_apply_coe`, `schurJet_jetSeries_eq_smul`, `equivariant`, `integrand_mem_smoothInvariants`, `realPairWeil_schurCoeffPoly`, `isOpen_stab`, `ω_ω`, `integral_algFormCoeff_blockEmb` ...
- **Live Definitions (13):** `pairWeilFinite`, `jetMatrix`, `IsLiftWeight`, `Kernel`, `ω`, `heisFinPart`, `match_1_1`, `thetaKernel`, `schurCoeffPoly`, `match_1_6`, `lift`, `match_1` ...

### `Lib.Weil.CompactLift.RallisFormula`
- **Depends on (6):** `Lib.CM.FormalGroup.FormalHeight`, `Lib.LocalGL.Green.LabelIdempotents`, `Lib.Shimura.IntegralModel.NeatLevel`, `Lib.SiegelWeil.OneVector.OneVector`, `Lib.SiegelWeil.RallisInner.SharpData`, `Lib.Weil.Periods.BesselIntegral`
- **Live Theorems (17):** `paramsCorrespond_iff`, `exists_lift_ofAlgForm_eq_smul`, `abs_log_mass_ratio_sub_le`, `integrable_moderate_mul_forms`, `eq_1`, `isThetaLift_thetaKernel`, `eq_1`, `height_reindex`, `eq_1`, `eq_1`, `eq_1`, `congr_simp` ...
- **Live Definitions (9):** `match_1_16`, `match_1_7`, `match_1_1`, `match_1_3`, `periodPairing`, `match_1_3`, `match_1_1`, `match_1_5`, `match_1_2`

### `Lib.Weil.Construction.DataProduct`
- **Depends on (2):** `Lib.GLn.SchurModule.RationalRep`, `Lib.Weil.Construction.PairDefs`
- **Live Theorems (16):** `omega_boxProd`, `realSigns_comp_split`, `signs_eq_one`, `weilMultiplier_fromBlocks`, `boxProd_vacElem`, `point_eq_one`, `jet_jetSeries_eq_theta`, `boxProd_rho`, `boxProd_integrated`, `instIsStdProdHomStdSpace`, `eq_1`, `isClosedEmbedding_blockEmb` ...
- **Live Definitions (7):** `boxes`, `IsStd`, `jetSeries`, `casesOn`, `blockEmb`, `schurJet`, `boxProd`

### `Lib.Weil.Construction.FiniteVacuum`
- **Depends on (3):** `Lib.Adelic.Adeles.AdeleSelfDual`, `Lib.Adelic.Unitary.SpaceGram`, `Lib.General.NumberTheory.UpsilonValues`
- **Live Theorems (30):** `two_mul_half`, `semichar_add`, `instIsAddHaarMeasureForall𝔸fLatticeMeasure`, `forall_psi₀_mul_eq_one_iff`, `isOpen_stdLattice`, `traceOneAdele_add_star`, `psi₀_congr`, `congr_simp`, `psi₀_apply`, `isVacuum_finVac`, `mem_stdLattice_iff_psi₀`, `star_mulVec_dot_mulVec` ...
- **Live Definitions (13):** `finHeis`, `finVac`, `match_1`, `match_1_2`, `half`, `psi₀`, `semichar`, `stdLattice`, `traceOneAdele`, `vacuumFn`, `ofMat`, `latticeMeasure` ...

### `Lib.Weil.Construction.FockThetaFunctions`
- **Depends on (3):** `Lib.Shimura.GoodReduction.ThetaOrthogonality`, `Lib.Shimura.Uniformisation.PeriodLattice`, `Lib.Weil.MixedModel.NameWeilAction`
- **Live Theorems (8):** `constantCoeff_jetSeries`, `exists_entireTheta_eq`, `exists_finiteImage_approx`, `denseRange_finiteImage`, `semichar_finiteImage`, `repeat_vectors`, `vecAtPoint_eq_adelicSum`, `entireTheta_translate_finiteImage`
- **Live Definitions (7):** `realImage`, `match_1_22`, `VacuumExpansion`, `IsJetConjugate`, `finiteImage`, `IsTightFrame`, `casesOn`

### `Lib.Weil.Construction.PairDefs`
- **Depends on (4):** `Lib.Adelic.Unitary.SpaceBasic`, `Lib.DiscreteSeries.Theta.OscillatorDefs`, `Lib.Weil.MixedModel.AdelicSum`, `Lib.Weil.Unramified.HeckeGL`
- **Live Theorems (81):** `glMultiplier_transpose`, `finMultiplier_inv`, `eq_smul`, `dataInner_eq_quotMean`, `dataInner_omega_of_vacElem`, `eq_1`, `upsilon_mul_finMultiplier`, `zero_apply`, `hasSum_dataInner`, `isContPeriodic`, `hom_J`, `exists_eq_apply_smul` ...
- **Live Definitions (57):** `ω`, `homSigns`, `hom`, `ϱ`, `instNormedSpaceComplex𝒮`, `finAction`, `ratVectors`, `realCoord`, `spaceChar`, `pairTheta`, `finVec`, `finMultiplier` ...

### `Lib.Weil.Construction.Projections`
- **Depends on (2):** `Lib.Weil.Construction.PairDefs`, `Lib.Weil.Fock.FockHarmonicCoeff`
- **Live Theorems (46):** `omega_integrated`, `mulVec_finVec`, `projOn_ϱ`, `projOn_ω`, `map_projOn_eq_const`, `eq_1`, `rho_finVec`, `omega_vacElem_sum`, `heisRep_right_rho`, `finHeisOp_vacElem`, `idem_univ`, `ϱ_swap` ...
- **Live Definitions (0):** _none_

### `Lib.Weil.Construction.SubmoduleNormedSpace`
- **Depends on (1):** `Lib.General.Groups.ValuationPair`
- **Live Theorems (13):** `moveBy_one`, `integral_norm_sq_eq_one`, `congr_simp`, `β_ne_zero`, `norm_le_one`, `β_mul_β`, `moveBy_ρ`, `β_zero_left`, `β_neg_left`, `β_neg_right`, `β_zero_right`, `conj_β` ...
- **Live Definitions (2):** `moveBy`, `instNormedSpaceComplexSubmoduleElem`

### `Lib.Weil.DualPair.DatumLevel`
- **Depends on (2):** `Lib.General.LinearAlgebra.BlockMatrices`, `Lib.Weil.DualPair.PairReal`
- **Live Theorems (1):** `exists_level_pairWeil`
- **Live Definitions (0):** _none_

### `Lib.Weil.DualPair.Flip`
- **Depends on (1):** `Lib.Weil.DualPair.PairSumNegation`
- **Live Theorems (7):** `realMap_flipCoords_polyVector`, `exists_pairTheta_flip`, `flipCoords_map_omega`, `val_flipIdele`, `flipSpace_x`, `flipCoords_apply`, `eq_1`
- **Live Definitions (5):** `flipCoords`, `flipSpace`, `match_1_1`, `flipPoly`, `flipIdele`

### `Lib.Weil.DualPair.FourierCoefficient`
- **Depends on (2):** `Lib.SiegelWeil.SingularForms.AdaptedHom`, `Lib.Weil.DualPair.ModularDataDecay`
- **Live Theorems (10):** `hasIntegrableTerms_integrated_name`, `centreCoeff_eq_integral_stabilizer`, `congr_simp`, `exists_tsum_thetaTerm_le`, `scaleIdele_ne_zero`, `mixedTerm_integrated`, `zeroTerm_integrated`, `centreCoeff_integral_eq_tsum`, `thetaTerm_ratEmbed_mul`, `eq_of_integrated_zeroTerm_eq`
- **Live Definitions (6):** `mixedModel`, `vacuumFactor`, `instMulActionMatrixOfForall`, `match_1_1`, `HasIntegrableTerms`, `thetaTerm`

### `Lib.Weil.DualPair.Kronecker`
- **Depends on (1):** `Lib.General.LinearAlgebra.ExtendColumns`
- **Live Theorems (2):** `val_kron_apply_coe`, `map_kronecker`
- **Live Definitions (2):** `kron`, `kroneckerGL`

### `Lib.Weil.DualPair.ModularDataDecay`
- **Depends on (1):** `Lib.Weil.DualPair.PairReal`
- **Live Theorems (31):** `exists_norm_theta_mul_le`, `lift_mul_right`, `modulusResidue_reduction`, `fixesLeft_lift`, `name_eq_zero_of_invariant`, `integral_lift_eq_integral_descent`, `integrable_theta_mul`, `lift_equivariant`, `exists_norm_name_le`, `isProperMap_inl`, `height_sum_le`, `exists_clm_lift` ...
- **Live Definitions (16):** `groupMap`, `liftBilin`, `match_1_3`, `match_1_1`, `lift`, `coordMatrix`, `match_1_1`, `weightFn`, `match_1_3`, `ModerateWeight`, `match_1_1`, `modulusResidue` ...

### `Lib.Weil.DualPair.PairReal`
- **Depends on (2):** `Lib.Adelic.CuspForms.Petersson`, `Lib.Weil.DualPair.PairSplitting`
- **Live Theorems (8):** `pairWeil_integrated`, `continuous_realPairWeil`, `realPairWeil_apply_apply`, `realPairWeil_polyVector`, `pairWeil_integrated_right`, `det_eq_prod_principalMinor`, `pairWeil_integrated_fin`, `pairWeil_integrated_all`
- **Live Definitions (4):** `PairFock`, `realPairWeil`, `pairHomInf`, `pairThetaKer`

### `Lib.Weil.DualPair.PairSplitting`
- **Depends on (3):** `Lib.Adelic.Landherr.WeakApprox`, `Lib.Weil.Fock.OscillatorPair`, `Lib.Weil.MixedModel.AdaptedSplitting`
- **Live Theorems (49):** `homSource_iAdelic`, `star_dot_matToVec`, `sourceTerm_levi`, `homTarget_iAdelic`, `continuous_det`, `continuous_onHom`, `chiAdelic_unitary`, `homSource_zeroTerm_pairWeil`, `zeroTerm_homSource_comp`, `theta_omega_ratEmbed_of_mul_k`, `varrho_pairWeil`, `homSource_kAdelic` ...
- **Live Definitions (7):** `homTarget`, `match_1_8`, `sourceTerm`, `instInvertibleMatrixJ`, `match_1_4`, `dualFrame`, `homSource`

### `Lib.Weil.DualPair.PairSumNegation`
- **Depends on (1):** `Lib.Weil.DualPair.PairSplitting`
- **Live Theorems (31):** `theta_boxProd`, `pairWeil_name_of_mem`, `onHom_mem_supportedOn`, `theta_boxProd_source`, `onHom_snd_inv_mulVec`, `exists_theta_omega_map`, `weilMultiplier_neg`, `commute_scalarFin`, `det_of_supportedOn`, `finMultiplier_onHom_left`, `exists_theta_negSource`, `onHom_atPlace_mem` ...
- **Live Definitions (3):** `negSource`, `scalarFin`, `match_1_1`

### `Lib.Weil.DualPair.ThetaIntegralLaws`
- **Depends on (5):** `Lib.Adelic.Adeles.ExtensionByZero`, `Lib.ClassField.HeckeL.AutCharLFunction`, `Lib.General.LinearAlgebra.PartnerAlgebra`, `Lib.Weil.DualPair.FourierCoefficient`, `Lib.Weil.DualPair.PairSumNegation`
- **Live Theorems (75):** `isIntegralUnit_iff_v_eq_one`, `exists_local_gauss_sum`, `tsum_lineTerm`, `stdRowDatum_mem`, `readsAt`, `eq_1`, `modKernel_mul_Kf_left`, `modKernel_sum_right`, `apply_det_eq_prod`, `star_notMem`, `eq_1`, `gram_map_real` ...
- **Live Definitions (55):** `vacuumDatum`, `match_1_1`, `L'`, `modKernelI`, `modKernelBilin`, `IsEquivariantLift`, `stdColDatum`, `atRealPlace`, `lineTerm`, `stdDatum`, `match_1`, `residueAt` ...

### `Lib.Weil.DualPair.TwoEdgesOnePair`
- **Depends on (2):** `Lib.Weil.DualPair.Flip`, `Lib.Weil.Periods.BesselIntegral`
- **Live Theorems (21):** `ratCoordMatrix_flipSpace`, `leftInverse_arrowTensor`, `eq_1`, `actsOnFrame_submatrix_ratCoordMatrix`, `theta_arrowProduct`, `arrowProduct_vacElem`, `arrowProduct_twistedPairWeil`, `kAdelic_mulVec`, `kAdelic_mul_submatrix`, `arrowTensor_map_liftWeilFin`, `pairWeil_homHeisOp`, `zeroTerm_omega_of_inclMatrix` ...
- **Live Definitions (6):** `arrowTensor`, `liftWeilFin`, `match_1_1`, `arrowProduct`, `flipSum`, `tripleWeil`

### `Lib.Weil.Fock.FockHarmonicCoeff`
- **Depends on (4):** `Lib.DiscreteSeries.CuspKernel.CircleMean`, `Lib.DiscreteSeries.Theta.OscillatorDefs`, `Lib.GLn.SchurModule.Nabla`, `Lib.Weil.Fock.MixedFockModel`
- **Live Theorems (8):** `fockMatrixCoeff_X_mul`, `exists_enorm_le_mul_weightedNorm_of_sub`, `realInner_polyVector`, `realInner_X_mul`, `denseRange_polyVector`, `fockMatrixCoeff_raiseOp_lowerOp`, `realWeil_vacVector_zero`, `fockMatrixCoeff_eq_realInner`
- **Live Definitions (5):** `instInvertibleMatrixComplexComplexLinearPart`, `fockMatrixCoeff`, `match_1_1`, `match_1_3`, `complexLinearPart`

### `Lib.Weil.Fock.FockTensor`
- **Depends on (4):** `Lib.DiscreteSeries.Haar.UnitaryNorm`, `Lib.General.Analysis.HolomorphicIntegral`, `Lib.General.Measure.HaarModulus`, `Lib.Weil.Construction.SubmoduleNormedSpace`
- **Live Theorems (89):** `modelInner_vacElem`, `integrable_exp_mul_realVac`, `polyVector_one`, `polyVector_apply`, `transport_apply`, `congr_simp`, `modelInner_weilRep`, `weilRep_eq_integral`, `eq_1`, `measurePreserving_equiv`, `exists_lift`, `eq_1` ...
- **Live Definitions (39):** `heisOp`, `equiv`, `instModuleComplexModel`, `toL1`, `polyVector`, `realMultiplier`, `weilRep`, `match_1_1`, `OrthogonalSum`, `realWeil`, `kernelIntegral`, `realAction` ...

### `Lib.Weil.Fock.MixedFockModel`
- **Depends on (1):** `Lib.Weil.Fock.FockTensor`
- **Live Theorems (22):** `isRapidDatum_vacVector`, `exists_weightedNorm_slice_le`, `isRapidDatum_integral`, `weightedNorm_eq`, `slice_vac`, `weightedNorm_realWeil_le`, `weightedNorm_polyVector_ne_top`, `norm_le_weightedNorm`, `eq_1`, `one_add_enorm_mulVec_le`, `eq_1`, `lintegral_weightedNorm_smul_le` ...
- **Live Definitions (10):** `K`, `IsRapidDatum`, `match_1_1`, `L`, `slice`, `match_1_1`, `match_1_1`, `weightedNorm`, `I`, `MixedModel`

### `Lib.Weil.Fock.OscillatorPair`
- **Depends on (3):** `Lib.DiscreteSeries.Rigidity.AnalyticVectors`, `Lib.Weil.DualPair.Kronecker`, `Lib.Weil.Fock.FockHarmonicCoeff`
- **Live Theorems (15):** `detTwist_apply`, `principalMinor_kronecker_one`, `isDerivedAction_detTwist`, `realInner_detTwist_pos`, `isUnitaryRep_detTwist`, `unitary_rep`, `oscillatorPair_detTwist`, `toOscillatorRep`, `commute`, `column_rep`, `derives`, `hasDerivAt_realWeil` ...
- **Live Definitions (9):** `OscillatorPair`, `casesOn`, `match_1_1`, `detTwist`, `OscillatorRep`, `match_1_1`, `match_1_3`, `match_1_3`, `pairHom`

### `Lib.Weil.Fock.ReproducingFormula`
- **Depends on (2):** `Lib.Cohomology.Etale.TestRings`, `Lib.GaloisRep.EvenRank.ThetaLift`
- **Live Theorems (6):** `prod_letterMinor_mem_holomorphicData`, `realInner_realPairWeil_eq_holMinorsPi`, `realPairWeil_mem_span_pairedDetProd`, `letterPoly_highestVector_holomorphic`, `reproducing_formula_modKernel`, `linSubst_letterMinor`
- **Live Definitions (0):** _none_

### `Lib.Weil.GaussSum.LocalHomUnit`
- **Depends on (1):** `Lib.General.LinearAlgebra.AdelicRingDefs`
- **Live Theorems (15):** `index_stabilizer_GL_vector`, `exists_primitive_residue_addChar`, `lift_pure`, `pure_congr`, `sum_addChar_trace_mul`, `isUnit_of_mapMatrix`, `sum_addChar_dotProduct`, `eq_1`, `exists_sum_smul_addChar_trace_eq`, `pure_smul`, `liftInPairs_pure`, `map_pure` ...
- **Live Definitions (9):** `lift`, `compUpTo`, `map`, `match_1`, `IsPrimitiveMulChar`, `liftInPairs`, `TensorChain`, `matrixFourier`, `pure`

### `Lib.Weil.Lift.Edge`
- **Depends on (3):** `Lib.Adelic.CuspForms.ReproducingKernel`, `Lib.DiscreteSeries.Theta.LocalThetaCorrespondence`, `Lib.Weil.DualPair.FourierCoefficient`
- **Live Theorems (9):** `lift_isForm_and_eq_realConv`, `isHalfEdge_of_oscillatorPair`, `integral_piTensor_eq_integratedRep`, `isEdge_jointHarmonic`, `toIsHalfEdge`, `isEdge_of_isJointHarmonic`, `isCuspKernel_source`, `inner_ne_zero`, `swapped`
- **Live Definitions (7):** `jointHarmonic`, `match_1_13`, `ParamsCorrespond`, `match_1_9`, `negIf`, `IsEdge`, `IsHalfEdge`

### `Lib.Weil.Lift.Staircase`
- **Depends on (2):** `Lib.ClassField.HeckeCharacter.LevelModulus`, `Lib.Weil.Lift.Edge`
- **Live Theorems (15):** `mul_sum_mem_rapidOfLevel`, `mul_modKernel_mem_rapidOfLevel`, `modDatum_vacVector`, `exists_heis_vacElem_eq_sum_modDatum`, `star_mem_rapidOfLevel`, `mem_holomorphicData_of_highestVector`, `isAdelicHol_pairTheta`, `integral_mul_sum_const_mul`, `isSchwartzBruhat_residueDatum`, `residueDatum_congr`, `staircase_harmonic_highest`, `liftFn_eq_residueDatum` ...
- **Live Definitions (8):** `IsAdelicHol`, `match_1_1`, `holomorphicData`, `maxOpNorm`, `rapidOfLevel`, `traceChar`, `staircaseWeight`, `match_1_1`

### `Lib.Weil.MixedModel.AdaptedSplitting`
- **Depends on (2):** `Lib.Adelic.Landherr.Landherr`, `Lib.Weil.MixedModel.NameWeilAction`
- **Live Theorems (106):** `exists_isAdapted_and_frame_eq`, `exists_zeroTerm_omega_eq_smul`, `exists_zeroTerm`, `ratMap_mul_toAdele`, `isMixedLaw_mixedTerm`, `continuous_radicalElt`, `comp_kAdelic`, `omega_projOn_of_isMixedLaw`, `radicalElt_mul`, `radicalElt_inv`, `hasSum_theta_mixedTerm`, `stdForm_mul_stdForm_mul` ...
- **Live Definitions (39):** `kCoord`, `zeroTerm`, `ActsOnFrame`, `hyperbolicSplitting`, `frameAt`, `match_1_1`, `symm`, `lAdelic`, `hypSigns`, `realMatrix`, `IsAdapted`, `iAdelic` ...

### `Lib.Weil.MixedModel.AdelicSum`
- **Depends on (2):** `Lib.Weil.Construction.FiniteVacuum`, `Lib.Weil.Fock.FockTensor`
- **Live Theorems (30):** `mat_mulVec_adelicSum`, `detOn_eq_prod`, `schrodingerAct_star`, `integrableOn`, `comp`, `congr_simp`, `schrodingerAct_schrodingerAct`, `compact_support`, `conj_scaleIdele_mul`, `schrodingerAct_idem`, `locally_constant`, `isLocallyConstant_psi₀` ...
- **Live Definitions (16):** `IsSchwartzBruhat`, `detOn`, `integralBox`, `cosetIndicator`, `match_1_1`, `localInner`, `realSigns`, `schrodingerComb`, `boxIndicator`, `adelicSum`, `match_1_3`, `match_1_1` ...

### `Lib.Weil.MixedModel.EquivariantCoefficients`
- **Depends on (2):** `Lib.SiegelWeil.StrongApproximation.EqualRankConstant`, `Lib.Weil.DualPair.ThetaIntegralLaws`
- **Live Theorems (16):** `mixedTerm_localDatum`, `invOnUnits_mul_div_star`, `congr_simp`, `congr_simp`, `eq_1`, `psi_apply`, `comp_mul_mem_ker`, `centreCoeff_shear`, `hasIntegralConductor_psi`, `congr_simp`, `eq_1`, `exists_idele_star_eq_unif` ...
- **Live Definitions (8):** `match_1_1`, `coneIntegrand`, `match_1_2`, `match_1_3`, `adaptedFrame`, `match_1_1`, `match_1_1`, `ψ`

### `Lib.Weil.MixedModel.NameModulus`
- **Depends on (2):** `Lib.General.Algebra.LatticeComplement`, `Lib.Weil.Construction.Projections`
- **Live Theorems (40):** `liftFn_single`, `factor_reduction`, `liftFn_apply`, `not_le_star`, `name_schrodingerAct_boxIndicator`, `dataInner_name`, `valued_generator`, `name_schrodingerComb`, `ϱ_name`, `reduction_eq_zero_iff`, `name_projOn`, `smul_name` ...
- **Live Definitions (15):** `modKernel`, `match_1_3`, `match_1_1`, `places`, `ResRing`, `name`, `liftFn`, `Modulus`, `heisenbergComb`, `reduction`, `modDatum`, `ideal` ...

### `Lib.Weil.MixedModel.NameWeilAction`
- **Depends on (2):** `Lib.Weil.Construction.DataProduct`, `Lib.Weil.MixedModel.NameModulus`
- **Live Theorems (39):** `eq_1`, `theta_integrated`, `isLocallyConstant_rho_finVec`, `boxProd_projOn`, `eq_1`, `map_ϱ`, `rho_finVec_mem_finitePart`, `projReal_of_mem_finitePart`, `omega_name`, `vacElem_mem_finitePart`, `map_name`, `vac_realEquiv` ...
- **Live Definitions (9):** `finEquiv`, `finitePart`, `map`, `realEquiv`, `φ`, `realMap`, `entireTheta`, `Std`, `starCoordEquiv`

### `Lib.Weil.MixedModel.RapidSections`
- **Depends on (2):** `Lib.General.LinearAlgebra.SmoothMatrices`, `Lib.Weil.Fock.MixedFockModel`
- **Live Theorems (1):** `exists_section`
- **Live Definitions (3):** `match_1_1`, `match_1_47`, `match_1_49`

### `Lib.Weil.Periods.BesselIntegral`
- **Depends on (2):** `Lib.Weil.CompactLift.BranchingPeriod`, `Lib.Weil.Periods.DegreeOfT`
- **Live Theorems (7):** `isCocompact_ratBessel`, `isFiniteMeasure_besselMeasure`, `integral_besselMeasure_eq_of_mean`, `finCoord_homAtPoint`, `homBicharacter_eq`, `exists_eichlerMap`, `instIsMulRightInvariantSubtypeGMemSubgroupBesselGroupHaar`
- **Live Definitions (8):** `homHeisOp`, `besselMeasure`, `homAtPoint`, `homBicharacter`, `twistedPairWeil`, `match_1_1`, `IsThetaLift`, `match_1_3`

### `Lib.Weil.Periods.DegreeOfT`
- **Depends on (1):** `Lib.Weil.Periods.FiniteBesselGroup`
- **Live Theorems (3):** `formAdjoint_stringMap_mul_stringMap`, `hasDegreeGe_neg_one_stringMap`, `hasDegreeGe_zero_mul_stringMap_mul_sub`
- **Live Definitions (1):** `ideleLogVal`

### `Lib.Weil.Periods.FiniteBesselGroup`
- **Depends on (2):** `Lib.Adelic.Unitary.SpaceBasic`, `Lib.General.NumberTheory.UpsilonValues`
- **Live Theorems (43):** `rat_mul`, `N_spec`, `eq_1`, `mem_besselGroup_iff`, `hasDegreeGe_zero_of_mem_besselGroup`, `inclX_mem_besselGroup`, `eq_1`, `eq_1`, `ratCoordMatrixFin_inclXFin`, `instIsClosedGCoeSubgroupRg`, `inclX_mem_ratBessel`, `J_inv_eq_gradedGram` ...
- **Live Definitions (25):** `shift`, `stringMap`, `besselFin`, `gradedGram`, `casesOn`, `ratCoordMatrix`, `nonnegMaps`, `ratCoordMatrixFin`, `HasDegreeGe`, `Grading`, `unipotent`, `IsGeneric` ...

### `Lib.Weil.Periods.UnfoldingStep`
- **Depends on (1):** `Lib.Weil.DualPair.TwoEdgesOnePair`
- **Live Theorems (23):** `exists_gradeOf_succ_isUnit_stringMap`, `integral_besselGroup_unfold`, `eq_of_survives`, `eq_1`, `agreesWithT_mul_iff`, `exists_splitting_constTerm`, `constTerm_congr_rat`, `hasSum_constTerm`, `exists_agreesWithT`, `instCountableQuotientSubtypeMatrix𝔸MemAddSubgroupRatMatricesNonnegMaps`, `constTerm_mul`, `mul_mem_ratMatrices` ...
- **Live Definitions (17):** `constTermAtT`, `match_1_8`, `match_1_9`, `unfoldStep`, `match_1_15`, `Survives`, `match_1_6`, `match_1_1`, `instMulActionProdSubtypeGMemSubgroupRatBesselRatParabolicQuotientMatrix𝔸AddSubgroupRatMatricesNonnegMaps`, `match_1_1`, `match_1_11`, `match_1_1` ...

### `Lib.Weil.Unramified.HeckeGL`
- **Depends on (2):** `Lib.Adelic.Adeles.AdelicModulus`, `Lib.Adelic.Unitary.CongruenceLevel`
- **Live Theorems (30):** `basicDoubleCoset_eq`, `fun_cases_unfolding`, `exists_residueKer_mul_eq`, `eq_def`, `finrank_residueKer`, `heckeFun_basicDoubleCoset_inv`, `heckeGL_zero`, `basicCosetRep_spec`, `residueOrZero_eq_zero`, `mul_inv_mem_Kw_iff`, `heckeGL_dual`, `eventually_localCongruence_subset` ...
- **Live Definitions (9):** `match_1_1`, `localCongruence`, `instFintypeSubmoduleResFieldForall`, `residueOrZero`, `basicCosetRep`, `match_1_3`, `residueKer`, `match_1_1`, `match_1_1`

### `Lib.Weil.Unramified.SphericalHecke`
- **Depends on (2):** `Lib.General.LinearAlgebra.CommonEigenvectors`, `Lib.Weil.Unramified.HeckeGL`
- **Live Theorems (28):** `sum_coeff_invOfUnit_smul_eq`, `exists_heckeSplit_eq_smul`, `levelSpace_le_sphericalAt`, `reduceFamily_liftResidue`, `smul`, `heckeSplit_comm_of_atPlace_mem`, `heckeSplit_adjoint`, `heckeSplit_mem_levelSpace`, `heckeSplit_comm`, `apply_liftResidue_eq`, `eq_1`, `mem_sphericalAt_iff` ...
- **Live Definitions (17):** `IsSphericalWith`, `heckePoly`, `IsSphericalOff`, `maxCompactAt`, `heckeSplit`, `Weight`, `HasHeckePolyAt`, `sphericalAt`, `liftResidue`, `match_1_2`, `IsEigenform`, `jumps` ...

### `Lib.Weil.Unramified.UniformiserScalar`
- **Depends on (1):** `Lib.ClassField.HeckeL.AutCharLFunction`
- **Live Theorems (0):** _none_
- **Live Definitions (1):** `frobValue`

## Main

### `Main`
- **Depends on (1):** `New.Main`
- **Live Theorems (5):** `LFunction_ne_zero_of_half_lt_re`, `riemannZeta_eq_zero_re`, `LFunction_eq_zero_re`, `riemannHypothesis`, `LFunction_eq_zero_re_of_isPrimitive`
- **Live Definitions (0):** _none_

## New.Columns

### `New.Columns.ChainValuation`
- **Depends on (2):** `New.Rows.MemberKernels`, `New.Trace.GoodIdempotent`
- **Live Theorems (66):** `card_le`, `lowColumns_lowBoxes_bounds`, `detPeriod_insert`, `placeOfInt_mul_mem_tops_iff`, `eq_1`, `chain_at_N`, `eq_1`, `span_isShort_eq_top`, `translateDatum_mem_standardData`, `sub_translate`, `m_dvd_orderOf`, `maxCompactAt_le_columnLevel` ...
- **Live Definitions (17):** `detKernel`, `jetExponent`, `match_1_1`, `centralGen`, `match_1_8`, `match_1_1`, `ramifiedColumns`, `IsShort`, `admissibleTranslations`, `match_1_1`, `detPeriod`, `ramifyingOp` ...

### `New.Columns.ColumnDefs`
- **Depends on (10):** `Lib.CM.Reciprocity.SemilinearWeilLaw`, `Lib.Cohomology.Etale.TestRings`, `Lib.General.Groups.CentralConvolution`, `Lib.Shimura.IntegralModel.NeatLevel`, `Lib.SiegelWeil.Formula.SiegelWeilFormula`, `New.Core.ModuleIndex`, `New.Data.Weights`, `New.Rows.StackedDeterminants`, `New.Seesaw.AdmissibleComb`, `New.Seesaw.NamesAtSplitLevel`
- **Live Theorems (122):** `norm_schurJet_le`, `coprime`, `le_c`, `card`, `instHasLogUpperLogCastRealChosenGroupOrderHMulOfNatLogX`, `norm_intVacuum_le`, `v6`, `intValuation_pi`, `ite_odd_eq_sub_emod`, `ψ_eq_one`, `ne_d_of_placeClass_eq`, `principalLevel_le_columnLevel` ...
- **Live Definitions (124):** `MFoldTwist`, `match_1_8`, `match_1_1`, `logLevelTarget`, `muFlat`, `G`, `match_1`, `z`, `X`, `keptColumns`, `chosenLevel`, `ψ` ...

### `New.Columns.SizeEstimates`
- **Depends on (2):** `New.Columns.ColumnDefs`, `New.Filling.BoxPartition`
- **Live Theorems (13):** `diagramWeight_le_by_index`, `eq_1`, `sum_allowedLoss_mul_log_le`, `card_stdClasses_le_exp_mul_log`, `card_classes_le`, `eq_1`, `primeSum_eq_sum_localAsk`, `eq_1`, `eq_1`, `norm_map_star_piG_sq`, `eq_1`, `jetSize_le_add` ...
- **Live Definitions (6):** `match_1_3`, `allowedLoss`, `match_1_1`, `nonsplitPrimes`, `heightPerRow`, `match_1_6`

### `New.Columns.TwistedHeckeType`
- **Depends on (2):** `New.Seesaw.LiftCharacters`, `New.TwistedHecke.ElementaryDivisors`
- **Live Theorems (7):** `chain₂_pairTranslates_eq_smul_chain`, `congr_simp`, `gaugeLe_Bmu_at_N`, `name_lastColDatum_mem_raises`, `eq_1`, `norm_detCharAt_diagN_le`, `hasType_markOperator`
- **Live Definitions (3):** `match_1_1`, `match_1_3`, `match_1_36`

## New.Core

### `New.Core.ModuleIndex`
- **Depends on (1):** `Lib.Adelic.Witt.FrameAction`
- **Live Theorems (8):** `sup`, `trans`, `comp`, `comap`, `map`, `of_le`, `of_det_dvd`, `prod`
- **Live Definitions (3):** `HasType`, `IndexDvd`, `match_1_1`

## New.Curve

### `New.Curve.KatzDivisibility`
- **Depends on (2):** `Lib.CM.FormalGroup.FormalHeight`, `Lib.General.Algebra.DepthBounds`
- **Live Theorems (7):** `exists_formal_parameter`, `jet_theta_prod_integral`, `exists_norm_eq_inv_pow_bounds`, `katz_divisibility_limit`, `eq_def`, `coeff_subst_tangent`, `norm_coeff_le_of_deriv`
- **Live Definitions (6):** `match_1_12`, `match_1_15`, `match_1_3`, `match_1_1`, `IsIntegralOnNullCone`, `match_1_1`

## New.Data

### `New.Data.Weights`
- **Depends on (4):** `Lib.ClassField.HeckeCharacter.SplittingCharExists`, `Lib.ClassField.HeckeL.AutCharLFunction`, `Lib.Weil.Construction.FockThetaFunctions`, `New.Curve.KatzDivisibility`
- **Live Theorems (233):** `different_eq_span_varpi`, `herm_mem_quadInt`, `latticeModule_cmCurve`, `placeClass_placeOfInt_eq_neg_one`, `eq_1`, `instHasLogBoundCastRealHPowNat`, `prod_varpi_eq_rootDiscr_pow`, `nominalWeight_mem_Icc`, `instHasLogUpperSumRealHAddOfCastCard`, `instHasLogBoundCastRealTHAddHMulOfNatLogXIteEqBoolTrue`, `instIsAbelianGaloisSubtypeComplexMemIntermediateFieldRatKE`, `frob_ext` ...
- **Live Definitions (102):** `Φ`, `Ω₀`, `jetScale`, `logX₁`, `cmCurve`, `d`, `match_1_17`, `instWeilDataE`, `vacuumRoot`, `match_1_2`, `match_1_1`, `N₀` ...

## New.DiscreteSeries

### `New.DiscreteSeries.BesselExistence`
- **Depends on (2):** `New.DiscreteSeries.RestrictionLemma`, `New.RealPlace.BesselOrthonormal`
- **Live Theorems (18):** `equiv_schur`, `deg_eq`, `kernel_fix`, `toIsBesselFunction`, `besselGraph_fst_mem_besselS`, `instIsOpenPosMeasureSubtypeProdGeneralLinearGroupBesselIndexComplexMemSubgroupG₁κUOfNatMatrixBesselGraphBesselGraphMeasure`, `besselGraph_trace_mul_sub_eq_zero`, `exists_isTwoFactor_besselPairHom`, `eq_1`, `isProperMap_fst_besselPairHom`, `besselGraphChart_apply_coe`, `besselGraphMeasure_isMulRightInvariant` ...
- **Live Definitions (12):** `toSignFrame`, `besselGraph`, `HasPeakAt`, `match_1_27`, `casesOn`, `besselGraphMeasure`, `match_1_2`, `besselGraphChart`, `Frame`, `besselPairHom`, `IsBessel`, `match_1_13`

### `New.DiscreteSeries.RestrictionLemma`
- **Depends on (3):** `Lib.DiscreteSeries.FlenstedJensen.TailBounds`, `Lib.General.LinearAlgebra.FramedCoefficient`, `Lib.Weil.DualPair.ModularDataDecay`
- **Live Theorems (28):** `weight_mem`, `sum_norm_lie_coordProj_sq`, `eq_1`, `sign_inr`, `exists_unitary_sub_one_eq_inclMatrix`, `dsCoeff_gaussian_shape`, `trace_eq`, `norm_sq_add_re_trace_le`, `exists_near_one`, `re_phase`, `sign_weight_right`, `dsCoeff_mul_eq_of_zero_weight_block` ...
- **Live Definitions (19):** `match_1_1`, `match_1_12`, `subOnePair`, `gapWeightedNormSq`, `match_1_9`, `laplaceIntegrand`, `IsTwoFactor`, `IsSteep`, `match_1_20`, `match_1_5`, `casesOn`, `match_1_11` ...

## New.Endgame

### `New.Endgame.LongForms`
- **Depends on (4):** `New.Exchange.CrudeRows`, `New.Rows.LiftVolumeHeight`, `New.Seesaw.SeesawTheorem`, `New.Selmer.FitTwistsExist`
- **Live Theorems (27):** `congr_simp`, `enough_forms`, `hcongr_7`, `eq_1`, `mem_raises`, `heightLe_volume_rows`, `integral_forms_long`, `hasType_prod_markOperator_pow`, `exists_rat_log_eq_and_padic_norm_eq`, `abs_mainHeight_add_remainder_le`, `gaugeLe_pow_jetCeil_smul`, `eq_1` ...
- **Live Definitions (11):** `projectedPoincare`, `remainder`, `mainHeight`, `mainAsk`, `match_1_1`, `liftLoss`, `IndexLe`, `match_1_2`, `scaledInclusion`, `match_1_3`, `integralRamified`

## New.Exchange

### `New.Exchange.AlgebraicPartDefs`
- **Depends on (2):** `New.Forms.AuxiliaryPair`, `New.Trace.GoodIdempotent`
- **Live Theorems (28):** `conjWeylRep_eq_one`, `toPoly_eq_rename_harmonicPoly`, `inner_trivialLift`, `unramified`, `card_neg_signsW`, `theta_pairWeil_fockDatum`, `card_Y_le`, `a_hasWeight`, `card_V`, `eq_1`, `harmonicPoly_eq_schurCoeffPoly`, `isLiftWeight` ...
- **Live Definitions (20):** `lValueData`, `μ`, `trivialLift`, `kernelValue`, `LValueData`, `chosenIndexEmb`, `intAlgPart`, `ψ`, `match_1_1`, `match_1_3`, `toLevelPlaces`, `chosenLevel` ...

### `New.Exchange.ChainNorms`
- **Depends on (2):** `New.Exchange.TriangleLevelExponent`, `New.SiegelWeil.DescentsVanishPlanes`
- **Live Theorems (24):** `isPrimitiveMulChar_of_isTameFor`, `exists_integrable_kernel_bound`, `eq_zero_of_weightedChain`, `one_square`, `inner_weightedChain_eq`, `cost_mul`, `stdLevelIndex_lastResLevel_eq`, `of_norm_sq_eq_mul_card_zpow`, `length_one`, `triNegEquiv_formRep`, `one`, `card_𝔪` ...
- **Live Definitions (15):** `CostsSquares`, `match_1_3`, `match_1_1`, `triNegEquiv`, `IsTriangle`, `match_1_1`, `match_1_4`, `TriForm`, `formNegEquiv`, `weightedChain`, `triLift`, `match_1_5` ...

### `New.Exchange.CrudeRows`
- **Depends on (2):** `New.Exchange.RowLadder`, `New.Exchange.SteepParameters`
- **Live Theorems (36):** `exists_mul_endPeriod_mem_embValRing`, `diagonalPeriodForm_formRep`, `crude_rows`, `endPeriod_le`, `hcongr_1`, `diagonalPeriodForm_tupleAction`, `gridLevelForms_eq_map_iotaPlus`, `iotaPlus_adjoint_weightedChain`, `exists_isLevelTidy_iotaPlus_eq`, `congr_simp`, `exists_isTidy_integral_eq_gridPeriod`, `eq_1` ...
- **Live Definitions (15):** `HasRoute`, `match_1_3`, `match_1_3`, `match_1_16`, `match_1_9`, `match_1_10`, `match_1_1`, `match_1_22`, `match_1_2`, `match_1_1`, `match_1_11`, `match_1_1` ...

### `New.Exchange.ExchangeTheorem`
- **Depends on (5):** `Lib.ClassField.HeckeCharacter.LevelModulus`, `Lib.SiegelWeil.Tower.LargeSideConstantTerm`, `Lib.Weil.DualPair.Flip`, `Lib.Weil.MixedModel.RapidSections`, `New.Exchange.SquareLawFourier`
- **Live Theorems (36):** `exists_stdExchange_removing_planes`, `exists_contDiff_witt`, `exchange_of_partners`, `centreCoeff_eq_zero_of_not_negative`, `eq_1`, `exists_equalRankThetaRatio_value`, `exists_isBaseAdapted`, `stdExchange_of_periods`, `thetaOnRealData_boxProd_eq_mul`, `exchange_theorem`, `partner_mem_of_stdColDatum`, `exists_common_coset_reps` ...
- **Live Definitions (47):** `match_1_8`, `thetaOnRealData`, `match_1_5`, `match_1_3`, `match_1_7`, `detVectorFn`, `matchingPairs`, `match_1_1`, `match_1_1`, `match_1_1`, `match_1_3`, `match_1_3` ...

### `New.Exchange.RowLadder`
- **Depends on (1):** `New.Exchange.ChainNorms`
- **Live Theorems (24):** `eq_1`, `bind`, `boxes_endWeightData_le`, `gridPathMap_congr`, `eq_1`, `eq_1`, `descent_past_gridPathMap`, `eq_1`, `eq_1`, `equivariant`, `eq_2`, `card_matrix_le_tupleBound` ...
- **Live Definitions (40):** `gridPath`, `match_1_1`, `endToAlgForm`, `tupleAction`, `endKernel`, `endDetExp`, `endDatum`, `legDescents`, `verticalEdge`, `IsShortSum`, `legEdges`, `GridDatum` ...

### `New.Exchange.SquareLawFourier`
- **Depends on (1):** `Lib.Weil.MixedModel.EquivariantCoefficients`
- **Live Theorems (20):** `sum_eq_sum_fromRows`, `partner_block`, `left_mul`, `right_mul`, `sum_eq_nextDatum`, `graphKernel_invLastRows_firstCols`, `injective_gl_inv_mul_mul`, `sum_fourier_eq_nextDatum`, `sum_eq_sum_fromCols`, `isForm_neg_iff_and_integral_neg`, `isForm_iff`, `exists_partner_kernel` ...
- **Live Definitions (9):** `match_1_3`, `nextDatum`, `graphKernel`, `match_1_6`, `blockInlGL`, `swapFirstTwo`, `inclusionDatum`, `match_1_1`, `SquareLaw`

### `New.Exchange.SteepParameters`
- **Depends on (2):** `New.DiscreteSeries.RestrictionLemma`, `New.Trace.GoodIdempotent`
- **Live Theorems (1):** `exists_isSteep`
- **Live Definitions (0):** _none_

### `New.Exchange.TriangleLevelExponent`
- **Depends on (3):** `New.Columns.SizeEstimates`, `New.Exchange.ExchangeTheorem`, `New.Seesaw.PairTensorData`
- **Live Theorems (31):** `lifts_auxLift`, `eq_1`, `norm_mul_gProd_pow_mem_modulus`, `weylGauge_pointKernel_le_one`, `congr_simp`, `lValueProd_eq`, `ratio_eq_intAlgPart_div`, `intAlgPart_ne_zero`, `auxLift_principalRep`, `norm_sq`, `lineMultiplier_integral_and_small`, `exists_isSphericalWith_iota` ...
- **Live Definitions (13):** `pointDatum`, `gramFactor`, `match_1_1`, `match_1_1`, `match_1_14`, `rallisTerm`, `match_1_3`, `pointKernel`, `lowerPoint`, `match_1_1`, `match_1_29`, `IsIntegralMeasure` ...

## New.Filling

### `New.Filling.AmplitudeSums`
- **Depends on (1):** `New.Filling.UnipotentCovolume`
- **Live Theorems (16):** `hasSum_amplitudeSum_change_of_weight`, `amplitudeSum_besselU_mul`, `tsum_integral_apply`, `amplitudeSum_move`, `lintegral_classCutoff_mul_prod`, `summable_amplitude`, `amplitudeSum_eq_zero_of_not_agrees`, `besselKernel_besselU_mul`, `besselFn_mul_of_mem_classUnip`, `instSigmaFiniteSubtypeGeneralLinearGroupBesselIndexComplexMemSubgroupG₁OrbitMeasureVolume`, `isStable_besselS`, `eq_1` ...
- **Live Definitions (2):** `match_1_1`, `instFintypeGRes`

### `New.Filling.BesselSystem`
- **Depends on (2):** `Lib.DiscreteSeries.CuspKernel.BesselSchurBound`, `New.Filling.EichlerFlag`
- **Live Theorems (16):** `exists_majorant`, `irreducible`, `isBesselFunction`, `eq_1`, `deg_pos`, `band_limits`, `lintegral_sq_full_eq`, `lintegral_sq_sub_le`, `tail`, `openCellConst_pos`, `eight_mul_rank_le`, `lintegral_sq_cut_le` ...
- **Live Definitions (23):** `besselSize`, `gramDiscReal`, `HasBandLimits`, `IsCutPair`, `casesOn`, `HasSchurBound`, `besselCorrelation`, `InCut`, `deg`, `SchurLe`, `rep`, `I` ...

### `New.Filling.BlockBound`
- **Depends on (2):** `New.Filling.ThinClasses`, `New.RealPlace.OpenCellBound`
- **Live Theorems (8):** `submoduleIndex_gIdele_smul`, `eq_1`, `norm_shared_vector_lt`, `tsum_invPowWeight_le_of_codim_le`, `enorm_amplitudeSum_le_classSize_top`, `enorm_amplitudeSum_le_classSize`, `sum_latticeDisc_inv_le`, `sum_pairWeight_le`
- **Live Definitions (17):** `match_1_7`, `match_1_4`, `match_1_12`, `match_1_15`, `match_1_3`, `match_1_12`, `match_1_1`, `match_1_16`, `match_1_9`, `match_1_1`, `match_1_20`, `match_1_11` ...

### `New.Filling.BoxPartition`
- **Depends on (6):** `Lib.General.Algebra.LatticeComplement`, `Lib.General.LinearAlgebra.PartnerAlgebra`, `Lib.Shimura.IntegralModel.NeatLevel`, `New.Filling.LatticeChart`, `New.Filling.StableCells`, `New.RealPlace.FrameNorm`
- **Live Theorems (83):** `eq_zero_of_ratMiddle_form_eq_zero`, `submoduleIndex_smul_ne_zero`, `norm_map_leadingMinor_le`, `eq_1`, `eq_1`, `of_size_bounds`, `framePair_last_eq_zFormPair_mul`, `submoduleIndex_smul_intVectors`, `gram_classCoordX₀`, `tsum_sublatticeDisc_inv_le`, `xRows_conjTranspose_mul_eq`, `tsum_le_of_colouring` ...
- **Live Definitions (50):** `match_1_20`, `classGauge`, `match_1_1`, `match_1_1`, `match_1_5`, `xRowsIndex`, `match_1_1`, `match_1_4`, `paddedLeading`, `saturationIndex`, `instTraceOne𝔸f_new`, `match_1_3` ...

### `New.Filling.CrudeBoundDefs`
- **Depends on (1):** `New.Filling.LevelBridge`
- **Live Theorems (1):** `reduction_apply_congr`
- **Live Definitions (18):** `HasCommonFlagVector`, `FixesNormAtLeast`, `termDiscNorm`, `classCoord`, `CharsAgree`, `commonLink`, `classCoordX₀`, `fixingSet`, `zFormPair`, `HasLevel`, `boxedPoints`, `countWeight` ...

### `New.Filling.DegreeBounds`
- **Depends on (1):** `New.Seesaw.BesselGeneric`
- **Live Theorems (1):** `exists_last_stage_map`
- **Live Definitions (0):** _none_

### `New.Filling.EichlerFlag`
- **Depends on (2):** `Lib.DiscreteSeries.Bruhat.BigCell`, `Lib.General.Topology.LocalDefs`
- **Live Theorems (18):** `step`, `eq_1`, `pi`, `eq_1`, `norm_bot_le`, `psi_zero`, `frameImage_one_mulVec`, `posSemidef`, `frameImage_mulVec`, `continuous`, `q5`, `isUnimodular_latMiddleGram` ...
- **Live Definitions (13):** `headWeight`, `framePair`, `middleBaseChange`, `isotropicFramePair`, `SieveSystem`, `frameDisc`, `dampedPower`, `link`, `linkMatrix`, `latMiddleGram`, `casesOn`, `finHeadWeight` ...

### `New.Filling.FillingAdmissible`
- **Depends on (2):** `Lib.Adelic.Adeles.FinitePlaceDensity`, `New.Filling.DegreeBounds`
- **Live Theorems (92):** `qz`, `zc`, `jk`, `z2`, `qv`, `qq`, `mem_principalLevel_iff`, `eq_1`, `enorm_floorForm_le`, `eq_1`, `ql`, `jz` ...
- **Live Definitions (56):** `match_1_1`, `match_1_1`, `match_1_20`, `IsStdLevel`, `qg`, `match_1_10`, `instFintypeCosets`, `match_1_20`, `jv`, `Cosets`, `match_1_6`, `qe` ...

### `New.Filling.FillingTheorem`
- **Depends on (3):** `New.Filling.BlockBound`, `New.Filling.RowDimension`, `New.Seesaw.UnfoldingStages`
- **Live Theorems (34):** `qa`, `one_determinant`, `ja`, `exists_few_translates`, `q3`, `q8`, `eq_1`, `jd`, `eq_1`, `hcongr_6`, `q7`, `jf` ...
- **Live Definitions (26):** `match_1_25`, `match_1_30`, `match_1_5`, `zm`, `match_1_19`, `match_1_8`, `match_1_14`, `match_1_15`, `IsSpread`, `match_1_1`, `match_1_1`, `match_1_29` ...

### `New.Filling.LatticeChart`
- **Depends on (1):** `New.Filling.CrudeBoundDefs`
- **Live Theorems (13):** `forall_inclHFin_sub_one_iff`, `eq_1`, `continuous_besselFn`, `classSum_eq_sum`, `isIntMatrix_middleBaseChange_mul`, `continuous_besselKernel`, `inclHFin_mem_latStabilizer`, `enorm_amplitude_le`, `reduction_inclHFin_eq_one_iff`, `enorm_besselKernel`, `isIntMatrix_scaleAt_sub_one`, `card_resField_eq_levelPrime` ...
- **Live Definitions (0):** _none_

### `New.Filling.LevelBridge`
- **Depends on (2):** `Lib.Adelic.Transference.MassBasic`, `New.Filling.BesselSystem`
- **Live Theorems (100):** `inclHFin_mem_besselH`, `span_ϖ`, `simpleRootSum_adelicToFin`, `eq_1`, `gram_basisScaleGL`, `ϖ_le`, `instIsHermUnitMiddleIndexLatMiddle`, `besselFn_adelicToInf_mul`, `aut_columnLevel`, `succ_le_b`, `ratToInf_apply`, `pow_chain` ...
- **Live Definitions (77):** `unipCovolume`, `termsOver`, `kappa`, `match_1_1`, `match_1_1`, `latStabilizer`, `principalLevel`, `columnLevel`, `match_1_1`, `g`, `inclHFin`, `IsAdmissible` ...

### `New.Filling.LinkPairing`
- **Depends on (1):** `New.Filling.BoxPartition`
- **Live Theorems (17):** `j2`, `s20_j9`, `j6`, `eq_1`, `eq_1`, `s20_j7`, `eq_1`, `one_le_xRowsIndex_and_saturationIndex`, `s20_j8`, `eq_1`, `j4`, `eq_1` ...
- **Live Definitions (7):** `match_1_2`, `match_1_3`, `match_1_19`, `match_1_1`, `match_1_21`, `match_1_8`, `match_1_1`

### `New.Filling.PoincareSeries`
- **Depends on (3):** `New.DiscreteSeries.BesselExistence`, `New.Filling.AmplitudeSums`, `New.Seesaw.GradingsOfY`
- **Live Theorems (22):** `finiteEquiv_eq_adelicToFin`, `integral_poincare`, `measurable_cutBessel`, `mem_stdPrincipalLevel_iff`, `tsum_cutBessel_classUnip`, `eq_1`, `congr_simp`, `J_eq_ratGram`, `isIdempotentKernel`, `eq_1`, `isBessel`, `jg` ...
- **Live Definitions (10):** `poincare`, `poincareMap`, `adelicEquiv`, `finiteEquiv`, `match_1_1`, `realHomeo`, `Fits`, `cutBessel`, `stdPrincipalLevel`, `ratEquiv`

### `New.Filling.RowDimension`
- **Depends on (2):** `New.Rows.Separation`, `New.Trace.GoodFormTransfer`
- **Live Theorems (1):** `decrPosition_paramW`
- **Live Definitions (0):** _none_

### `New.Filling.StableCells`
- **Depends on (1):** `New.Filling.CrudeBoundDefs`
- **Live Theorems (15):** `mem_link_iff_orthogonal`, `isotropicFramePair_mulVec_eq_zero_iff`, `eq_1`, `besselU_mul`, `exists_frameImage_eq_of_isNormalForm`, `link_big_cell_eq_iff`, `link_besselU_mul`, `eq_1`, `linkMatrix_mulVec`, `splitGram_mulVec`, `mem_link`, `frameDisc_frameGram_besselU_mul` ...
- **Live Definitions (2):** `match_1_1`, `match_1_1`

### `New.Filling.ThinClasses`
- **Depends on (2):** `New.Filling.AmplitudeSums`, `New.RealPlace.VolumeKernel`
- **Live Theorems (23):** `measurable_schurWeight`, `eq_1`, `energy_add_le`, `le_classSize_and_cellMass_le`, `eq_1`, `tsum_schurIntegral_le`, `eq_1`, `eq_1`, `amplitudeSum_split`, `energy_sub_cut_le`, `inCut_of_besselKernel_ne_zero`, `eq_1` ...
- **Live Definitions (6):** `linkEnergy`, `energy`, `boxCutoff`, `schurWeight`, `schurIntegral`, `classSize`

### `New.Filling.UnipotentCovolume`
- **Depends on (3):** `Lib.General.NumberTheory.FundamentalDomains`, `New.Filling.BoxPartition`, `New.RealPlace.BesselOrthonormal`
- **Live Theorems (3):** `eq_1`, `eq_1`, `lintegral_classCutoff_eq_unipCovolume`
- **Live Definitions (3):** `match_1_18`, `match_1_3`, `match_1_16`

## New.Forms

### `New.Forms.AuxiliaryPair`
- **Depends on (2):** `Lib.Weil.Lift.Staircase`, `New.Rows.StackedDeterminants`
- **Live Theorems (16):** `paramsCorrespond`, `realPairWeil_harmonicPoly`, `ord_eq`, `colsMinus_eq_zero`, `pairWeil_fockDatum`, `eq_1`, `upsilon_eq_sum`, `realPairWeil_fockLetters`, `isEdge`, `colsPlus_eq_zero`, `conjKernel_equivariant`, `exists_isJointHarmonic` ...
- **Live Definitions (7):** `TwistGL`, `FitsParams`, `twistLift`, `casesOn`, `levelIndicator`, `paramV`, `instFintypeTwistGL`

## New.Lift

### `New.Lift.CokernelKillers`
- **Depends on (2):** `Lib.PadicHodge.BlochKato.BlochKato`, `New.Lift.HodgeExpansion`
- **Live Theorems (21):** `constantAt_mem_locLetterPart`, `exists_z_pow_mem_liftIdeal`, `mem_liftIdeal_zero_of_mem_one`, `tau_pow_smul_mem_ainfLattice_of_chi`, `zp`, `zero_mem`, `of_isSafe`, `mem_liftIdeal_of_mul_E_pow`, `sum_twoWindows_le`, `phi_pow_smul_constantAt`, `mul_E_pow_mem_liftIdeal_one`, `killsCokernel_of_isUnramified` ...
- **Live Definitions (30):** `projTriv`, `match_1_2`, `wittFst`, `match_1_3`, `match_1_1`, `match_1_1`, `IsSafe`, `PairingSide`, `trivLattice`, `match_1_1`, `α`, `match_1` ...

### `New.Lift.ExponentLattices`
- **Depends on (1):** `Lib.PadicHodge.WachGamma.GaloisOnFrames`
- **Live Theorems (28):** `smul_sub_mem_withExponents`, `coordRetract_of_mem_kisinLoc`, `frobEUnit_zpow_smul_mem_kisinLoc`, `mem_withExponents_of_le`, `exists_coordRetract`, `span_kisinLoc`, `kisinLocAinf_le_fracSpan`, `smul_sub_mem_zTau_kisinLocAinf`, `valueAt_mem_valueField`, `zs`, `mem_withExponents_of_mem_hodgeFil`, `mem_withExponents_of_smul` ...
- **Live Definitions (15):** `match_1_1`, `match_1_1`, `match_1_1`, `match_1_1`, `match_1_3`, `coordRetract`, `cost`, `match_1_1`, `locLetterPart`, `match_1_1`, `match_1_1`, `match_1_1` ...

### `New.Lift.ExponentTheorems`
- **Depends on (2):** `Lib.PadicHodge.Crystalline.GoodCriterion`, `New.Lift.CokernelKillers`
- **Live Theorems (49):** `kU`, `eq_1`, `q4`, `few_low_jumps`, `apply_varpi`, `k2`, `vH`, `jT`, `vV`, `tameGen_pow_smul_z`, `zF`, `qH` ...
- **Live Definitions (44):** `match_1_6`, `match_1_9`, `SidePairing`, `zetaE`, `match_1_19`, `wK`, `match_1_1`, `vQ`, `TameChart`, `tameGen`, `match_1_5`, `match_1_1` ...

### `New.Lift.HodgeExpansion`
- **Depends on (1):** `New.Lift.ExponentLattices`
- **Live Theorems (14):** `kR`, `qL`, `mem_withExponents_stdExponent_iff`, `letterProj_mem_withExponents`, `qO`, `qD`, `qP`, `coordRetract_mem_withExponents`, `jY`, `letterProj_mem_of_valueFieldPoints`, `j5`, `jI` ...
- **Live Definitions (15):** `match_1_1`, `frobExponent`, `match_1_3`, `match_1_1`, `s21_v7`, `match_1_2`, `match_1_1`, `match_1_6`, `match_1_1`, `instModulePadicIntSubmoduleElemSubtypeAinfMemSubalgebraWittFqFSAmbientKisinLoc_new`, `match_1_20`, `wittPairing` ...

## New.Main

### `New.Main`
- **Depends on (2):** `Lib.Analytic.QuadraticTwist.ZeroFreeTwist`, `New.Endgame.LongForms`
- **Live Theorems (11):** `grh`, `eventually_primeError_le_rpow`, `exists_mul_principal`, `exists_three_term_free`, `star_inequality`, `eventually_moment_le`, `zeta_zeros_on_line`, `exists_data`, `entireL_ne_zero_of_primeError_le`, `zeros_on_line`, `exists_window_sub_mul_le`
- **Live Definitions (13):** `match_1_5`, `match_1_3`, `match_1_1`, `match_1_1`, `match_1_1`, `match_1_2`, `match_1_1`, `match_1_19`, `match_1_52`, `match_1_6`, `match_1_50`, `match_1_7` ...

## New.Patching

### `New.Patching.OnePrimeTie`
- **Depends on (3):** `Lib.GaloisRep.LocalGlobal.TypeFrobenius`, `Lib.LocalGL.TaylorWiles.AuxPlaceOperators`, `New.Selmer.RibetFirstOrder`
- **Live Theorems (9):** `qK`, `k4`, `exists_diagOp_mem_ellIntegralForms`, `vO`, `eq_1`, `congr_simp`, `charpoly_mem_heckeAlgebra`, `wY`, `kP`
- **Live Definitions (9):** `match_1_3`, `match_1_9`, `match_1_12`, `zO`, `match_1_9`, `match_1_7`, `match_1_2`, `jC`, `match_1_4`

## New.RealPlace

### `New.RealPlace.BandLimits`
- **Depends on (4):** `Lib.DiscreteSeries.Bruhat.ComplexFloorMeasure`, `New.Filling.StableCells`, `New.RealPlace.BesselOrthonormal`, `New.RealPlace.LocalTheorem`
- **Live Theorems (34):** `eq_1`, `congr_simp`, `z2`, `pow_seven_le_k`, `wA`, `complexLevel_boxSet`, `complexLevel_g`, `eq_1`, `vX`, `instIsHaarMeasureSubtypeGeneralLinearGroupBesselIndexComplexMemSubgroupGMiddleGramOfNatGroupMeasureκNeK₀ComplexLevel`, `toIsCutPair`, `two_le_b` ...
- **Live Definitions (15):** `complexLevel`, `match_1_1`, `RealPlaceSizes`, `match_1_16`, `match_1_4`, `IsCutBessel`, `match_1_125`, `match_1_121`, `gauge`, `match_1_1`, `match_29`, `v6` ...

### `New.RealPlace.BesselCut`
- **Depends on (2):** `New.DiscreteSeries.BesselExistence`, `New.RealPlace.OpenCellBound`
- **Live Theorems (2):** `hasSchurBound_of_convolve_eq`, `exists_cut_isCutPair`
- **Live Definitions (2):** `match_1_5`, `match_1_3`

### `New.RealPlace.BesselOrthonormal`
- **Depends on (4):** `Lib.DiscreteSeries.Bessel.BesselNormInvariance`, `Lib.DiscreteSeries.Bessel.RealMeasures`, `Lib.General.Analysis.HolomorphicIntegral`, `New.RealPlace.FrameNorm`
- **Live Theorems (28):** `vP`, `qI`, `vK`, `eq_1`, `jK`, `orthonormal`, `wR`, `jX`, `zN`, `qF`, `eq_1`, `vA` ...
- **Live Definitions (23):** `match_1`, `qG`, `match_1_1`, `match_1_1`, `match_1_28`, `jU`, `zM`, `j1`, `match_1_1`, `kS`, `qY`, `s21_z6` ...

### `New.RealPlace.FrameNorm`
- **Depends on (1):** `New.Filling.BesselSystem`
- **Live Theorems (18):** `norm_inner_J₁_le`, `norm_sum_le_mul_norm_sum_frameVector`, `vS`, `realFrameGram_eq_inner`, `realFrameGram_mul_invariant`, `besselSize_besselS_mul`, `norm_frameVector_le`, `besselSize_le_of_dual`, `frameVector_eq_sum`, `wZ`, `exists_norm_le_of_besselSize_le`, `jM` ...
- **Live Definitions (2):** `match_1_18`, `match_1_1`

### `New.RealPlace.LocalTheorem`
- **Depends on (2):** `New.Filling.BesselSystem`, `New.RealPlace.WeightPlancherel`
- **Live Theorems (29):** `lintegral_positions_le`, `isPairingKernel_self`, `eq_1`, `law`, `zB`, `formModulus_le_formMajorant`, `isCompact_hasMatSize`, `eq_1`, `exists_mul_mem_box`, `formModulus_sq_le_of_heads`, `formModulus_sq_le_of_char`, `toIsBoundedMeasurable` ...
- **Live Definitions (20):** `formIntegrand`, `IsBessel`, `match_1_3`, `match_1_1`, `match_1_1`, `match_1_14`, `match_1_3`, `selfNormProduct`, `formMajorant`, `IsCut`, `headDensity`, `match_1_10` ...

### `New.RealPlace.OpenCellBound`
- **Depends on (2):** `New.Filling.StableCells`, `New.RealPlace.BesselOrthonormal`
- **Live Theorems (2):** `open_cell`, `eq_1`
- **Live Definitions (3):** `match_1_9`, `match_1`, `match_1_7`

### `New.RealPlace.VolumeKernel`
- **Depends on (1):** `New.Filling.LinkPairing`
- **Live Theorems (10):** `tsum_inv_index_pow_le_of_congr`, `col_eq_zero_of_norm_lt_one`, `frameVolume_pos`, `frameX₀Part_unipotentOf_inv_mul`, `wT`, `jG`, `frameVolume_mul_left`, `eq_of_frameImage_eq`, `exists_kernel_frameVolume_le`, `exists_frameImage_toRows₂_eq_add`
- **Live Definitions (6):** `match_1_1`, `match_1_5`, `match_1_3`, `match_1_1`, `frameX₀Part`, `frameVolume`

### `New.RealPlace.WeightPlancherel`
- **Depends on (2):** `Lib.DiscreteSeries.Bruhat.BigCell`, `Lib.DiscreteSeries.CuspKernel.CircleMean`
- **Live Theorems (132):** `kL`, `qN`, `qX`, `mulVec`, `minors_mem_ofSize`, `w0`, `instSFiniteSubtypeGeneralLinearGroupBesselIndexMemSubgroupGFloorMeasure`, `s21_j8`, `kK`, `kV`, `zQ`, `vD` ...
- **Live Definitions (61):** `vR`, `match_1_9`, `toHyperbolicBasis`, `floorValues`, `match_1_3`, `Level`, `HasMatSize`, `stackMeasure`, `match_1_1`, `qJ`, `match_1_1`, `selfNorm` ...

## New.Rows

### `New.Rows.Carrier`
- **Depends on (2):** `New.Exchange.ExchangeTheorem`, `New.Rows.StackedDeterminants`
- **Live Theorems (11):** `explicit_matching`, `stdClassSum_det_modKernel_eq`, `real_matching`, `card_neg_blockSigns`, `realPairWeil_stackedDetProd`, `stdClassSum_rowStabilizer_eq`, `explicit_matching_of_sum`, `isRapid_modKernel`, `eq_1`, `stdClassSum_carrierXi_eq_carrierForm`, `val_posBlockEmb_apply_coe`
- **Live Definitions (7):** `posBlockEmb`, `match_1_7`, `blockSigns`, `matchedPoly`, `match_1_1`, `match_1_3`, `match_1_1`

### `New.Rows.ComparisonForms`
- **Depends on (2):** `New.Filling.FillingTheorem`, `New.Rows.RowVolume`
- **Live Theorems (8):** `zS`, `kO`, `kG`, `eq_1`, `comparisonForm_apply`, `exists_comparison_forms`, `q2`, `instFiniteComplexSmallFormValues`
- **Live Definitions (10):** `instInnerProductSpaceComplexSmallFormValues`, `instNormedAddCommGroupSmallFormValues`, `comparisonForm`, `Tables`, `loss`, `match_1_1`, `smallHookNumber`, `zV`, `SmallFormValues`, `match_1_83`

### `New.Rows.GluedFormTheta`
- **Depends on (2):** `New.Columns.SizeEstimates`, `New.Rows.MemberKernels`
- **Live Theorems (14):** `kW`, `exists_cols_eq_zero`, `indicator_eq_sum`, `wO`, `integral`, `mem_supportedOn`, `kF`, `reduceAt_conj_eq_one`, `kQ`, `theta_pointForm`, `wE`, `eq_1` ...
- **Live Definitions (18):** `match_1_32`, `match_1_20`, `match_1_18`, `match_1_1`, `match_1_16`, `weilScalar`, `reducedInverse`, `IsGlued`, `zD`, `DividedLattice`, `qC`, `match_1_9` ...

### `New.Rows.LiftVolumeHeight`
- **Depends on (1):** `New.Rows.ComparisonForms`
- **Live Theorems (13):** `norm_det_compressedGramOp_arch_le`, `exists_test_form_inner_kernelForm`, `smul_apply_xiSum`, `adjoint_comp_eq_conj_smul`, `exists_twisted_classSum_ge`, `exists_factorisation_le`, `heightLe_liftVolume_ratio`, `heightLe_inv_ratio`, `norm_det_compressedGramOp_padic_le`, `det_compressedGramOp`, `xiSum_mem`, `heightLe_inv_heckeValueProd_div` ...
- **Live Definitions (9):** `match_1_45`, `match_1_3`, `match_1_7`, `match_1_5`, `match_1_1`, `match_1_1`, `xiSum`, `compressedGramOp`, `match_1_27`

### `New.Rows.MemberKernels`
- **Depends on (2):** `New.Columns.ColumnDefs`, `New.Forms.AuxiliaryPair`
- **Live Theorems (26):** `modKernel_embFin_mul`, `s22_p6`, `s22_w1`, `nonsplit`, `congr_simp`, `exists_modKernel_integral_bound`, `toIsMarked`, `theta_pointForm`, `s22_d4`, `served`, `card_resRing_le`, `exists_algEquiv_norm_eq` ...
- **Live Definitions (23):** `casesOn`, `match_1_1`, `translateDatum`, `rowFixingLevel`, `Bμ`, `casesOn`, `lowColumns`, `cosetKernelSum`, `integralColumns`, `kernelVector`, `match_1_1`, `pointForm` ...

### `New.Rows.MemberOrthogonality`
- **Depends on (5):** `Lib.Shimura.ComplexTheta.PeriodVanishing`, `New.Exchange.RowLadder`, `New.Rows.GluedFormTheta`, `New.Seesaw.BesselGeneric`, `New.Selmer.LevelPlacesChosen`
- **Live Theorems (11):** `s22_k9`, `twistedCentralOp_trivialLift`, `normSqAt_goodProjTranslate_le`, `twistedCentralOp_kernelForm`, `goodProjTranslate_mem_integralForms`, `rank_one_bound`, `inner_twistedCentralOp`, `v5`, `g9`, `s22_j2`, `stdClassSum_inner_productForm_eq_zero`
- **Live Definitions (10):** `match_1_3`, `match_1_1`, `match_1_33`, `twistedCentralOp`, `match_1_35`, `match_1_19`, `match_1_11`, `match_1_20`, `centralRep`, `match_1_9`

### `New.Rows.RowVolume`
- **Depends on (1):** `New.Trace.GoodFormTransfer`
- **Live Theorems (6):** `volume_iota_eq_prod_liftVolume`, `groupAlgAction_auxLift`, `eq_1`, `eq_1`, `range_tupleIdem_le`, `range_goodLift_le`
- **Live Definitions (4):** `Θ`, `match_1_1`, `𝔷`, `liftVolume`

### `New.Rows.Separation`
- **Depends on (6):** `Lib.DiscreteSeries.Holomorphic.NearMaximum`, `Lib.Weil.Fock.ReproducingFormula`, `New.Filling.DegreeBounds`, `New.Rows.Carrier`, `New.Rows.MemberOrthogonality`, `New.Selmer.HeckeStableSubspaces`
- **Live Theorems (22):** `congr_simp`, `eq_1`, `norm_realInner_realHeisOp_le`, `eq_zero_of_integral_fNatural_tableTheta`, `isolation`, `o9`, `log_norm_map_norm_sq_trivialLift`, `congr_simp`, `cosetKernelSum_eq_fNatural`, `eq_1`, `g7`, `b0` ...
- **Live Definitions (11):** `match_1_1`, `y8`, `match_1_5`, `match_1_1`, `match_1_34`, `heckeValueProd`, `n9`, `tableTheta`, `eSign`, `match_1_1`, `match_1_50`

### `New.Rows.StackedDeterminants`
- **Depends on (1):** `Lib.ClassField.HeckeCharacter.LevelModulus`
- **Live Theorems (26):** `eq_1`, `tame_eq_one`, `heckePolyOnForms_eq_smul`, `hasWeight`, `levelModulus_ideal_le`, `s22_m5`, `tensorPoly_vecMulVec`, `eq_1`, `genIdele_apply_of_notMem`, `genResidue_smul_eq_iff`, `hcongr_6`, `map_block_eq_blockGL` ...
- **Live Definitions (61):** `genIdele`, `match_1_1`, `incl`, `match_1_3`, `c1`, `FixesColsOff`, `rankDiff`, `testValue`, `conjKernel`, `dividedEmb`, `reduceToR₀`, `ChosenGL` ...

## New.Seesaw

### `New.Seesaw.AdmissibleComb`
- **Depends on (3):** `Lib.Adelic.CuspForms.ClassReps`, `Lib.ClassField.HeckeCharacter.SplittingCharOnU1`, `Lib.Weil.DualPair.TwoEdgesOnePair`
- **Live Theorems (39):** `of_eq_isOfFinOrder_smul`, `intertwines`, `pure`, `q5`, `single`, `d2`, `s22_j5`, `y3`, `smul_mem`, `bind`, `gram_incl`, `congr_simp` ...
- **Live Definitions (29):** `zeroPart`, `IsAdmissibleComb`, `gradedLatticeBasis`, `casesOn`, `GradeZeroPart`, `gradeOne`, `m9`, `embX`, `splitting`, `splitting`, `z9`, `s22_v4` ...

### `New.Seesaw.BesselGeneric`
- **Depends on (5):** `New.Exchange.SteepParameters`, `New.Filling.PoincareSeries`, `New.RealPlace.BandLimits`, `New.RealPlace.BesselCut`, `New.Seesaw.PairTensorData`
- **Live Theorems (21):** `adelicToFin_adelicEquiv_inclX`, `exists_besselSystem`, `eq_1`, `filling_fits`, `eq_1`, `p4`, `n1`, `c4`, `card_X₀`, `congr_simp`, `j7`, `q9` ...
- **Live Definitions (16):** `match_1`, `Q4`, `columnCoords`, `match_1_43`, `match_1_42`, `match_1_3`, `match_26`, `weylBesselEquiv`, `unitarySignFrameY`, `Q2`, `match_1_1`, `match_1_2` ...

### `New.Seesaw.GradingsOfY`
- **Depends on (3):** `Lib.SiegelWeil.RallisInner.SharpData`, `Lib.Weil.Periods.UnfoldingStep`, `New.Exchange.AlgebraicPartDefs`
- **Live Theorems (20):** `s22_v1`, `s22_y0`, `levelY_le_chosenLevel`, `p5`, `card_GL_levelModulus`, `eq_1`, `f9`, `eq_1`, `card_parabolic_blockNumber`, `blockNumber_eq_zero`, `c8`, `algFormRep_iota` ...
- **Live Definitions (37):** `iotaAtLevel`, `c7`, `q3`, `inclY`, `z0`, `ι`, `blockNumber`, `match_1`, `z7`, `b9`, `match_1_12`, `match_1_6` ...

### `New.Seesaw.LiftCharacters`
- **Depends on (1):** `New.Columns.ChainValuation`
- **Live Theorems (16):** `congr_simp`, `isSplitLevel_nonInducedPlaces`, `restrictToY_of_diag`, `mem_ramified_of_mem_ramifiedColumns`, `eq_1`, `w9`, `weylNormSq_restrictToY_le`, `atPlaces_conj_mem_mirabolic`, `b5`, `restrictToY`, `exists_indexDvd_fourierOp_pow`, `eq_1` ...
- **Live Definitions (6):** `conjEmbedGL`, `nonInducedRep`, `nonInducedPlaces`, `match_1_3`, `match_1_1`, `diagPointN`

### `New.Seesaw.NamesAtSplitLevel`
- **Depends on (1):** `Lib.Weil.Lift.Staircase`
- **Live Theorems (47):** `translateSum_eq_sum_name`, `natCast_mem_iff`, `eq_1`, `instIsLocalHomSubtypeLocProdMemSubringOForallFinPlaceFinsetZModRingHomReduction`, `eq_1`, `mirabolic_fix_fourierOp`, `sum_chain_mem_nsmul`, `s22_q0`, `s22_z8`, `liftFn_apply`, `s22_y2`, `congr_simp` ...
- **Live Definitions (33):** `s22_q2`, `reduction`, `translateSum`, `match_1_1`, `name`, `match_1_18`, `lastRowDatum`, `chain₂`, `j3`, `lastBasisVector`, `ramified`, `match_1_4` ...

### `New.Seesaw.PairTensorData`
- **Depends on (6):** `Lib.Adelic.Hecke.ClassSumBounds`, `Lib.GLn.Dual.DualWeights`, `Lib.LocalGL.TraceFormula.TraceComparison`, `New.Columns.ChainValuation`, `New.Exchange.SquareLawFourier`, `New.Seesaw.GradingsOfY`
- **Live Theorems (74):** `isConjKernelPair_gridKernel`, `card_detIndex`, `isPosFirstOrder_orderW`, `k9`, `instNeZeroNatM`, `two_mul_card_detIndex_add_le`, `s22_v2`, `card_detIndex_add_bigCharExp`, `pow`, `congr_simp`, `eq_1`, `conjHolWeight_kernelWeight_bounds` ...
- **Live Definitions (86):** `gridModulus`, `gridChar`, `Q1`, `match_1`, `match_1_1`, `match_1_18`, `match_1_7`, `heckeOnGood`, `IsFitFamily`, `match_1`, `n0`, `HeightLe` ...

### `New.Seesaw.SeesawTheorem`
- **Depends on (1):** `New.Filling.FillingTheorem`
- **Live Theorems (3):** `k8`, `seesaw`, `d3`
- **Live Definitions (5):** `match_1_8`, `match_1_6`, `match_1_12`, `match_1_10`, `match_1_3`

### `New.Seesaw.UnfoldingStages`
- **Depends on (3):** `New.Columns.TwistedHeckeType`, `New.Filling.FillingAdmissible`, `New.Trace.LabelRigidity`
- **Live Theorems (22):** `s22_y9`, `eq_1`, `step`, `f3`, `triangular`, `g8`, `g1`, `congr_simp`, `inv`, `diag_eq`, `b4`, `eq_1` ...
- **Live Definitions (12):** `match_1_1`, `match_1_5`, `HasNearLines`, `casesOn`, `match_1_12`, `match_1`, `match_1_10`, `match_1_7`, `match_1_1`, `IsAdaptedAt`, `IsAdaptedBasis`, `s22_z2`

## New.Selmer

### `New.Selmer.BaseLevelOfLabel`
- **Depends on (5):** `Lib.ClassField.GaloisCohomology.TameCocycles`, `Lib.LocalGL.TaylorWiles.HeckeAlgebra`, `New.Rows.Carrier`, `New.Selmer.HeckeStableSubspaces`, `New.Trace.LabelRigidity`
- **Live Theorems (45):** `unramified`, `s23_q9`, `char_frob`, `isFrob`, `eq_1`, `continuous_unitary`, `auxiliary`, `prod_dvd`, `val_insert_le`, `s23_v6`, `s23_k3`, `s23_z6` ...
- **Live Definitions (37):** `IsAnticyclotomicAt`, `match_1_24`, `s23_z5`, `twistAtPoint`, `AuxPrimeData`, `match_1_4`, `match_1_3`, `match_1_3`, `match_1_15`, `unionWithConj`, `s23_v1`, `match_1_1` ...

### `New.Selmer.BlocksAndCocycles`
- **Depends on (1):** `Lib.ClassField.Places.SelmerDefs`
- **Live Theorems (1):** `exists_graph_subrepresentation`
- **Live Definitions (9):** `match_1_7`, `match_1`, `match_1`, `match_1_5`, `match_1_1`, `blockRep`, `instFintypeRowBlockIndex`, `RowBlockIndex`, `obeyingCocycles`

### `New.Selmer.FitTwistsExist`
- **Depends on (7):** `Lib.ClassField.LocalDuality.CrystallineDuality`, `Lib.Cyclotomic.OddSha.OddShaBound`, `New.Filling.RowDimension`, `New.Lift.ExponentTheorems`, `New.Patching.OnePrimeTie`, `New.Rows.RowVolume`, `New.Selmer.BaseLevelOfLabel`
- **Live Theorems (49):** `eq_1`, `f6`, `isLocallyConstant`, `map_conj_mul`, `eq_3`, `eq_1`, `eq_2`, `odd`, `j8`, `eq_1`, `eq_1`, `s23_m2` ...
- **Live Definitions (57):** `match_1_1`, `match_1_11`, `match_1_4`, `match_1_9`, `t2`, `match_1_1`, `match_1_4`, `match_1_32`, `match_1_1`, `match_1_1`, `match_1_11`, `match_1_3` ...

### `New.Selmer.HeckeStableSubspaces`
- **Depends on (3):** `Lib.Adelic.CuspForms.BaseLevel`, `New.Selmer.BlocksAndCocycles`, `New.Selmer.LevelPlacesChosen`
- **Live Theorems (51):** `exists_chosen_notMem_placesDividing`, `s23_n5`, `frequently_isSplit_notMem_places`, `w7`, `toIsRowType`, `s23_c6`, `isLabel`, `toLevelPlaces_eq`, `continuous`, `card_le_of_subset_placesAboveG`, `ellVal_le_crudeUnit`, `rank_mem` ...
- **Live Definitions (31):** `localChart`, `ZfAt`, `match_1_1`, `t0`, `IsColumn`, `match_1_1`, `chiOneInv`, `HasRow`, `match_1_3`, `casesOn`, `cmSign`, `casesOn` ...

### `New.Selmer.LevelPlacesChosen`
- **Depends on (2):** `Lib.GaloisRep.Main.AvatarCompatibility`, `New.Exchange.TriangleLevelExponent`
- **Live Theorems (10):** `z9`, `eq_1`, `s23_w6`, `s23_q2`, `placesDividing_union_subset_badPlaces`, `f7`, `g6`, `continuous_cycInv`, `s23_z8`, `star_mem_placesAboveG`
- **Live Definitions (5):** `placesAboveG`, `AbsGal`, `invAvatar`, `badPlaces`, `instUnramCMFieldE`

### `New.Selmer.RibetFirstOrder`
- **Depends on (2):** `Lib.General.Algebra.BlockFittingBound`, `New.Selmer.BlocksAndCocycles`
- **Live Theorems (4):** `f9`, `r5`, `blockFlattenAlgEquiv_apply`, `g1`
- **Live Definitions (9):** `match_1_1`, `s23_f3`, `match_1_13`, `IsTraceIdeal`, `s23_q7`, `blockFlattenAlgEquiv`, `match_1_25`, `match_1_10`, `IsRibetElement`

## New.SiegelWeil

### `New.SiegelWeil.DescentsVanishPlanes`
- **Depends on (1):** `New.Exchange.AlgebraicPartDefs`
- **Live Theorems (7):** `descentsVanish_of_reflectionSum`, `k8`, `isAutomorphic_star_algFormCoeff`, `h7`, `m4`, `smul_chosenGLRep_eq`, `descentsVanish_add_planes`
- **Live Definitions (2):** `match_1_19`, `match_1_2`

## New.Trace

### `New.Trace.GoodFormTransfer`
- **Depends on (1):** `New.Trace.LabelRigidity`
- **Live Theorems (5):** `finrank_rows_eq_finrank_goodForms`, `det_heckeOnGood_eq`, `exists_common_hecke_rallis`, `s23_c7`, `d2`
- **Live Definitions (2):** `match_1_2`, `match_1_5`

### `New.Trace.GoodIdempotent`
- **Depends on (1):** `New.Columns.ColumnDefs`
- **Live Theorems (44):** `isCuspKernel_paramW`, `card_gridIndex`, `congr_eq_1`, `instIsStdERowIndexSpaceWM`, `entrySign_eq`, `card_neg_gridSigns_eq_sum`, `hasGap_paramW`, `exists_spaceY`, `nonempty_modulus_places`, `eq_1`, `isUnimodular_gradedLatticeBasis_gram`, `eq_1` ...
- **Live Definitions (38):** `GridIndex`, `match_1`, `levelPlaces`, `gridWeight`, `latticeScale`, `match_1_8`, `match_1`, `match_1_22`, `match_1_24`, `match_1_6`, `chosenIdele`, `indexEquivY` ...

### `New.Trace.LabelRigidity`
- **Depends on (3):** `Lib.GaloisRep.LocalGlobal.LabelCompatibility`, `New.Exchange.ChainNorms`, `New.Selmer.LevelPlacesChosen`
- **Live Theorems (5):** `isEigenform_of_hasHeckePolyAt`, `hasParahoricType_chosenGLRep`, `occurringLabels_subsingleton`, `hasRigidLabels_spaceY_zero`, `hasRigidLabels_spaceW`
- **Live Definitions (2):** `HasRigidLabels`, `match_1_7`

## New.TwistedHecke

### `New.TwistedHecke.ElementaryDivisors`
- **Depends on (4):** `Lib.General.Algebra.ZerosCostDegree`, `Lib.General.LinearAlgebra.HaarUnique`, `Lib.LocalGL.Green.CuspidalAtScalars`, `New.Core.ModuleIndex`
- **Live Theorems (73):** `eq_1`, `frobenius_congr`, `root_lemma`, `frobOperator_map`, `antitone`, `instIsRealFiltrationAdicFiltration`, `det_interlacing_indicator`, `frobenius_pow_congr`, `sum_deepIndicator`, `map_C_mul_mul_C`, `exists_invariant_diagonal_form`, `volume_inter_slab_eq_signed_sum` ...
- **Live Definitions (62):** `match_1_10`, `letterRep`, `excessCond`, `gaussFiltration`, `match_1_2`, `pieriCone`, `match_1_2`, `letterConj`, `match_1_4`, `frobOperator`, `indexWeight`, `match_1_1` ...
