# Decisions (D4 and D5 settled after re-review of 427dc55)

- **D4:** keep the WGR--HEAT wording unchanged.
- **D5:** the sentence "the few differing proteins were mostly general cellular functions rather than plausible retron accessory factors" was deleted as unsupported by the conflicting sources.

The quotations and the table below are retained as the record.

## D4. "distant similarity to WGR--HEAT proteins" (chapter, section "What is conserved around the RT?")
Source: `TASK_C_neighborhood_2026-11-24/targeted_v2/notes/TARGETED_NONPADLOC_ANNOTATION_FINDINGS.md` (modified 2026-11-25 00:36), which is later than the corrigendum the independent reviewer cited (`corrigendum_v1`, 2026-11-24 21:13).

> l. 5-7: "The 264 long proteins at rank 2 of the conserved module are a **divergent homolog of the WGR-HEAT protein family over their C-terminal ~510 residues**. That assignment is supported by two instruments of different ancestry landing on the same residues, and by 12 independent representatives. It is *not* supported by any curated profile library: Pfam-A 37.0 and the 1,139 Mestre-independent DefenseFinder profiles name none of them, and PADLOC's own thresholds reject the WGR call in all 264."
> l. 14: "[ ~930-aa divergent WGR-HEAT-like protein, no curated annotation ] - [ SWIM-domain protein ] - RT"
> l. 68-69: "WGRPOS's consensus carries WGR *and* HEAT -- which is exactly what the PADLOC profile name `wgr-heat_cluster216` asserts, independently confirmed here from Pfam."
> l. 107-108: "The alignment is consistently the **C-terminal half** of the query against the C-terminal two-thirds of the WGR-HEAT family -- never the N-terminal ~400 residues, which remain unexplained by anything."
> l. 144-147: "**No function is demonstrated.** 'Divergent WGR-HEAT-like' is a homology statement over 514 profile columns at Probab 97.3. [...] nothing here measures binding, catalysis, or any activity, and no structure of any of these proteins exists."
> l. 163 and 184: the test "finds no repeat in the HEAT-bearing positive controls either, and no degenerate-repeat [...]"; a further install is needed "to test the HEAT/ARM reading properly".

Reading: the chapter's wording matches the later note's homology statement (to the WGR-HEAT *family*, as named by the PADLOC profile), but the HEAT *repeat* itself was not tested, and the N-terminal ~400 residues are unexplained. Options: keep; or write "divergent homolog of the WGR--HEAT family over its C-terminal part, with no curated annotation".

## D5. Annotation status of the differing groups ("mostly general cellular functions")
`G1_DIFFERING_CONTRASTS_DETAIL.tsv` has 11 rows over 6 contrasts. `present_pfam_status` is the status for the CDS in the state that is present; the group-level architecture is from `G1_column_eligibility.tsv`.

| Contrast | Group | Pfam status of the present state | Group-level Pfam architecture |
|---|---|---|---|
| C011 | grp_6260d25f16c7 | NOT_SEARCHED | CSD |
| C033 | grp_680ece0ae186 | NOT_SEARCHED | none on any member |
| C052 | grp_31182b07f7a8 | ANNOTATED | Aldedh |
| C071 | grp_88fd62e60fab | ANNOTATED | MFS_1, TRI12, Sugar_tr |
| C071 | grp_94f183864d67 | NO_HIT | none on any member |
| C071 | grp_bb6131fe001b | ANNOTATED | YidC_periplas, 60KD_IMP |
| C110 | grp_07b39ef1e974 | NOT_SEARCHED | MFS_1, MFS_4 |
| C110 | grp_fc3783f66bf8 | ANNOTATED | CTD6 |
| C115 | grp_3f27a3e219ab | ANNOTATED | SmpB |
| C115 | grp_7544d8bfcad7 | ANNOTATED | Polyketide_cyc2, Polyketide_cyc |
| C129 | grp_d7eb277e2793 | NOT_SEARCHED | none on any member |

Counts: ANNOTATED 6, NOT_SEARCHED 4, NO_HIT 1. At group level, 3 of 11 have no Pfam architecture on any member and 8 do (CSD, aldehyde dehydrogenase, MFS x2, YidC, CTD6, SmpB, polyketide cyclase). `HANDOFF_SCIENTIFIC_STATUS.md` §3 names "an MFS transporter, YidC, an aldehyde dehydrogenase, SmpB, a polyketide cyclase and two unannotated groups" for "7 differing cells"; the units (cells vs rows) are not reconciled, and CSD and CTD6 are not in that list. Options: keep the sentence; or "most differing groups carry domains of general cellular families (transporter, aldehyde dehydrogenase, YidC, SmpB, polyketide cyclase); three have none".

## A1. NikA-like
`NikA-like` is **PF21983.1**, "Mobilization protein NikA" (72 aa), in the local Pfam-A 37.0 (`pfam_a.hmm`), the conjugative-relaxosome family and not the nickel-transport protein. The chapter sentence was therefore qualified, not deleted.
