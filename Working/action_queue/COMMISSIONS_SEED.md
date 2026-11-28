# COMMISSIONS_SEED — machine-readable open commissions

**Generated views must not be edited.** This seed is only for commissions that predate reliable GO filenames, or that the skills themselves commission. The generator merges this with Handoffs scans. Close an item only by filing a handoff that names its `id` and a close verb.

```yaml
- id: core_dependency_map
  commissioned: 2026-09-30
  handoff: Handoffs/AC_Dependency_Tracking_Design_Proposal_Four_Classes_Generated_Not_Curated_20260930.md
  renewed:
    - 2026-10-30
    - 2026-11-07
  owner: Cursor Main
  blocks: [v10_19_3_amendment_drafts, roshan_show_node, signature_source_base, shared_face_search]
  blocked-by: []
  note: Skills SKILL_dependency-map.md and SKILL_action-queue.md make this mandatory. Built for external landscape 10-30; Core graph never built.

- id: action_queue_generator
  commissioned: 2026-11-07
  handoff: Handoffs/SKILL_action-queue.md
  owner: Cursor Main
  blocks: []
  blocked-by: []
  note: Queue must be generated from the handoff record.

- id: v10_19_3_amendment_drafts
  commissioned: 2026-11-06
  handoff: Handoffs/GO_AC_Finish_The_Repair_Two_Reads_Then_One_Register_Then_The_Cut_20261108.md
  owner: AC
  blocks: [v10_19_3_cut]
  blocked-by: [twelve_companions_minimal_repair]
  note: Register HELD until twelve untested companions pass the title test. One-pass register then covers seven withdrawals + Parts/C12 amend rows + full blast objects — not the C02 slice alone.

- id: v10_19_3_cut
  commissioned: 2026-11-02
  handoff: Handoffs/DIRECTIVE_AC_v10_19_3_Is_The_Last_Act_Of_NTE_Then_The_Fork_Begins_From_The_Map_20261102.md
  owner: Greg
  blocks: [roshan_show_node, signature_source_base, shared_face_search, fork_folder]
  blocked-by: [v10_19_3_amendment_drafts]
  note: Greg ratifies after AC drafts. Deposit falls toward 24 after C2 withdrawal.

- id: roshan_show_node
  commissioned: 2026-11-02
  handoff: Handoffs/DIRECTIVE_AC_Roshan_Show_PRL_Node_Queued_Behind_v10_19_3_Plus_Candidate_Gap_With_BFT_20261102.md
  owner: Cursor Main
  blocks: []
  blocked-by: [v10_19_3_cut]
  note: Fetch primary. Gate behind v10.19.3.

- id: signature_source_base
  commissioned: 2026-11-05
  handoff: Handoffs/DIRECTIVE_AC_to_Cursor_Shared_Face_Prior_Work_Search_Plus_Build_Signature_Region_Source_Base_20261105.md
  owner: Cursor Main
  blocks: []
  blocked-by: [v10_19_3_cut]
  note: Foster-Muller and DHJV nodes built. Rest of source base and shared-face search open.

- id: shared_face_search
  commissioned: 2026-11-05
  handoff: Handoffs/DIRECTIVE_AC_to_Cursor_Shared_Face_Prior_Work_Search_Plus_Build_Signature_Region_Source_Base_20261105.md
  owner: Cursor Main
  blocks: []
  blocked-by: [v10_19_3_cut]
  note: Task A of the same directive.

- id: fork_folder
  commissioned: 2026-11-02
  handoff: Handoffs/SCOPE_AC_The_Fork_New_Folder_Method_Carries_Forward_As_Corrected_20261102.md
  owner: Greg
  blocks: []
  blocked-by: [v10_19_3_cut]
  note: DRAFT scope. Not started.

- id: book_forced_majorana_live_sentences
  commissioned: 2026-11-02
  handoff: Handoffs/Handoff_CursorMain_to_AC_Greg_Manifest_Section3_Pointer_And_Book_Enumeration_20261102.md
  owner: PC
  blocks: []
  blocked-by: []
  note: Enumeration filed. Seven live sentences. PC drafts; AC rules on deposited claims.

- id: x_from_metrics_defect
  commissioned: 2026-11-01
  handoff: Handoffs/RULING_AC_Deposited_Section4_Understates_Jammer_Self_Correction_Upheld_Recommend_v10_19_1_20261101.md
  owner: Cursor Main
  blocks: [round6_legal_metric_rerun]
  blocked-by: []
  note: Priority 1 in the bimetric programme. Live X not patched. Legal-metric retry filed; historical Round 6 still suspended.

- id: round6_legal_metric_rerun
  commissioned: 2026-11-01
  handoff: Handoffs/Handoff_CursorMain_to_AC_Greg_Deposit_Published_DOI_23853677_v10_19_2_20261101.md
  owner: Cursor Main
  blocks: []
  blocked-by: [x_from_metrics_defect]
  note: Round 6 stays suspended pending a legal-metric path through the raising sqrt. Retry medians filed; main() not re-run.

- id: real_h0_hessian_opsi4
  commissioned: 2026-11-01
  handoff: Handoffs/RULING_AC_Stage3_Accepted_Render_On_GO_Opsi4_Survives_Not_Ratified_Control_Vacuous_20261101.md
  owner: Cursor Main
  blocks: []
  blocked-by: []
  note: Real-H0 Hessian O(ψ⁴) with a non-vacuous g-only control. Frozen g-only control remains vacuous for every D.

- id: methodology_paper_reframe
  commissioned: 2026-11-02
  handoff: Handoffs/RULING_AC_Deposit_Contradicts_Itself_Companion2_Carries_Refuted_Claim_v10_19_3_Mandatory_Five_Items_20261102.md
  owner: PC
  blocks: []
  blocked-by: []
  note: Process found the error in eight minutes and failed to propagate it for seventeen days.

- id: monograph_length_scoping
  commissioned: 2026-11-02
  handoff: Handoffs/RULING_AC_Deposit_Contradicts_Itself_Companion2_Carries_Refuted_Claim_v10_19_3_Mandatory_Five_Items_20261102.md
  owner: PC
  blocks: []
  blocked-by: []
  note: Scope both lengths (10k and 25–35k) before Greg chooses.

- id: gap1_standalone_note
  commissioned: 2026-11-02
  handoff: Handoffs/RULING_AC_Four_Corrections_To_Own_Directive_Correlation_Exclusion_Overstated_And_Withdrawn_20261105.md
  owner: Scratch
  blocks: []
  blocked-by: []
  note: Scratch-led Gap-1 note; Jammer B-4 credited. Owner was blank; skill forbids blank — Scratch assigned as lead.

- id: map_subsumption_edges
  commissioned: 2026-10-31
  handoff: Handoffs/Handoff_Claude_Jammer_to_AC_Cursor_Scratch_Greg_Signature_Region_Verified_FM_Builds_With_Four_Fixes_DHJV_Bubble_Static_And_Inverted_S2_Overstated_CW_Linear_Scope_Not_Refuted_Edge3_Constrains_DHJV_Section9_Unread_20261105.md
  owner: Cursor Main
  blocks: []
  blocked-by: []
  note: Subsumption edges for surviving_phase_stabiliser_reduction under Gleason and Busch; textbook note on Omega_k. Unapplied as of Jammer 10-31 / 11-07.

- id: nucleation_expansion_gap
  commissioned: 2026-11-06
  handoff: Handoffs/RULING_AC_Jammer_Six_Findings_Accepted_AC_Over_Corrected_On_Craig_Weinstein_DHJV_Geometry_Inverted_20261106.md
  owner: Scratch
  blocks: []
  blocked-by: []
  note: Is there a published nucleation-and-expansion mechanism with Lorentzian region INSIDE?

- id: authorship_second_jammer_file_20261026
  commissioned: 2026-10-26
  handoff: Handoffs/Handoff_Claude_Jammer_to_AC_Cursor_Greg_Signature_Nodes_Verified_Two_Edge_Flags_No_Generated_Queue_Yet_Nine_Open_Commissions_Missing_From_Seed_Authorship_Item_Hits_14_Days_1109_20261107.md
  owner: Greg
  blocks: []
  blocked-by: []
  note: Second Claude Jammer file of 2026-10-26 01:36Z unresolved. Reaches 14-day decision rule on 2026-11-09. Decision owner Greg.

- id: c12_blocking_read
  commissioned: 2026-11-08
  handoff: Handoffs/GO_AC_Finish_The_Repair_Two_Reads_Then_One_Register_Then_The_Cut_20261108.md
  owner: Cursor Main
  blocks: [v10_19_3_amendment_drafts]
  blocked-by: []
  note: PASS amend 2026-11-08. kappa0 stays on C12.

- id: parts_unset_claims_pass
  commissioned: 2026-11-08
  handoff: Handoffs/GO_AC_Finish_The_Repair_Two_Reads_Then_One_Register_Then_The_Cut_20261108.md
  owner: Cursor Main
  blocks: [v10_19_3_amendment_drafts]
  blocked-by: []
  note: Line grades filed 2026-11-08. Parts AMEND. Eighth object su2_generation_eigenmodes added after Jammer C7.

- id: c7_amend_attack
  commissioned: 2026-11-08
  handoff: Handoffs/GO_AC_Finish_The_Repair_Two_Reads_Then_One_Register_Then_The_Cut_20261108.md
  owner: Jammer
  blocks: [v10_19_3_amendment_drafts]
  blocked-by: []
  note: Delivered. Verdict WITHDRAW — seven withdrawals not six.

- id: book_scope_review
  commissioned: 2026-11-08
  handoff: Handoffs/Handoff_PC_to_Greg_AC_Jammer_Book_Scoped_Thesis_Substituted_Plus_Eight_Count_Requests_Dispatched_20261108.md
  owner: Jammer
  blocks: []
  blocked-by: []
  note: Review filed Working/Book_Scope_v0_1_REVIEW_….md

- id: pedagogical_notes_deposit_scope
  commissioned: 2026-11-08
  handoff: Handoffs/DEFECT_PC_to_AC_Cursor_Greg_Born_Rule_Uniqueness_Claim_Is_Live_In_A_Pedagogical_Note_Tenth_Instance_In_PCs_Own_Folder_Outside_The_Map_Scope_20261108.md
  owner: Cursor Main
  blocks: []
  blocked-by: []
  note: Zenodo check done 2026-11-08 — Pedagogical Notes OUT of all three DOIs.

- id: pc_count_ac_dispatch_failures
  commissioned: 2026-11-08
  handoff: Handoffs/Handoff_PC_to_Greg_AC_Jammer_Book_Scoped_Thesis_Substituted_Plus_Eight_Count_Requests_Dispatched_20261108.md
  owner: AC
  blocks: []
  blocked-by: []
  note: PC count demand — dispatch failures. AC to enumerate or drop.

- id: pc_count_ac_inflated_exclusions
  commissioned: 2026-11-08
  handoff: Handoffs/Handoff_PC_to_Greg_AC_Jammer_Book_Scoped_Thesis_Substituted_Plus_Eight_Count_Requests_Dispatched_20261108.md
  owner: AC
  blocks: []
  blocked-by: []
  note: PC count demand — inflated exclusions. AC to enumerate or drop.

- id: pc_count_ac_propagation_failures
  commissioned: 2026-11-08
  handoff: Handoffs/Handoff_PC_to_Greg_AC_Jammer_Book_Scoped_Thesis_Substituted_Plus_Eight_Count_Requests_Dispatched_20261108.md
  owner: AC
  blocks: []
  blocked-by: []
  note: PC count demand — propagation failures. AC to enumerate or drop.

- id: pc_count_cursor_45_loci
  commissioned: 2026-11-08
  handoff: Handoffs/Handoff_PC_to_Greg_AC_Jammer_Book_Scoped_Thesis_Substituted_Plus_Eight_Count_Requests_Dispatched_20261108.md
  owner: Cursor Main
  blocks: []
  blocked-by: []
  note: PC count demand — ~45 loci enumeration. Cursor lane.

- id: scratch_confirm_c7_generation_adjoint
  commissioned: 2026-11-08
  handoff: Handoffs/Handoff_Claude_Jammer_to_AC_Cursor_Scratch_Greg_C12_And_Parts_Stay_Amend_Seventeen_Missed_False_Loci_Born_Rule_Uniqueness_Live_In_Part1_Two_Withdrawn_Joins_Live_Twelve_Companions_Untested_Hold_The_Register_20261108.md
  owner: Scratch
  blocks: []
  blocked-by: []
  note: Confirm or refute C7 generations-onto-SU(2)_L generators finding.

- id: scratch_a4_arithmetic_check
  commissioned: 2026-11-08
  handoff: Handoffs/Handoff_Claude_Jammer_to_AC_Cursor_Scratch_Greg_C12_And_Parts_Stay_Amend_Seventeen_Missed_False_Loci_Born_Rule_Uniqueness_Live_In_Part1_Two_Withdrawn_Joins_Live_Twelve_Companions_Untested_Hold_The_Register_20261108.md
  owner: Scratch
  blocks: []
  blocked-by: []
  note: Check Jammer a4=0 arithmetic E4=(12-48+36)/r^4=0.

- id: twelve_companions_minimal_repair
  commissioned: 2026-11-08
  handoff: Handoffs/RULING_AC_Register_Held_Twelve_Companions_Never_Tested_Born_Rule_Live_In_Part1_Split_Confirmed_20261108.md
  owner: Greg
  blocks: [v10_19_3_amendment_drafts]
  blocked-by: [scratch_four_c8_c9_c11_c14]
  note: "Jammer four DONE (C10/C13 withdraw; C18 PASS; C21 amend). Cursor four DONE. Outstanding Scratch C8/C9/C11/C14. Nine withdrawals if Scratch confirms C10 legs 2–3."

- id: jammer_four_c10_c13_c18_c21
  commissioned: 2026-11-08
  handoff: Handoffs/Handoff_Claude_Jammer_to_AC_Scratch_Cursor_Greg_Jammer_Four_Done_C10_Withdraw_C13_Withdraw_Lean_C18_Pass_C21_Amend_RH_Singlets_H_GB_Not_Gauge_Birth_Second_Jammer_Session_Flag_20261108.md
  owner: Jammer
  blocks: []
  blocked-by: []
  note: Delivered. AC ruled C13 withdraw.

- id: scratch_four_c8_c9_c11_c14
  commissioned: 2026-11-08
  handoff: Handoffs/RULING_AC_Register_Held_Twelve_Companions_Never_Tested_Born_Rule_Live_In_Part1_Split_Confirmed_20261108.md
  owner: Scratch
  blocks: [twelve_companions_minimal_repair]
  blocked-by: []
  note: Outstanding. Also C10 legs 2–3 arithmetic, C7 generation/adjoint, a4 check.

- id: gupta_samaras_ccc_tl_bbn_node
  commissioned: 2026-11-08
  handoff: Handoffs/DIRECTIVE_AC_Gupta_Samaras_CCC_TL_BBN_Node_Test_Cannot_Fail_Rate_Scaling_Is_An_Ansatz_20261108.md
  owner: Cursor Main
  blocks: []
  blocked-by: [v10_19_3_cut]
  note: Queued behind twelve + register. Node not started.

- id: authorship_second_jammer_session_0212z
  commissioned: 2026-11-08
  handoff: Handoffs/Note_Claude_Jammer_Greg_Confirms_1512_GO_Was_Issued_PreReg_Authority_Settled_Authorship_Of_The_0212Z_File_Still_A_Second_Session_20261108.md
  owner: Greg
  blocks: []
  blocked-by: []
  note: Same class as 10-26 authorship. Decide with that item (14-day bites 11-09).

- id: foundation_map_generator_hardening
  commissioned: 2026-11-08
  handoff: Handoffs/RULING_AC_Six_Withdrawals_Closure_Record_Becomes_Load_Bearing_Plus_Forward_Plan_For_The_Map_20261108.md
  owner: Cursor Main
  blocks: []
  blocked-by: [v10_19_3_cut]
  note: AC §7 — incremental regen, stable node ids, unparsed-edge report. Behind cut.
```
