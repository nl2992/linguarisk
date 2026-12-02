# Protocol (DRAFT, not frozen)
Phases: 0 literature/novelty/data/hardware; 1 minimal implementation + cheap pilot; 2 strongest-baseline reproduction + dev; 3 refinement only if the pilot shows a problem; 4 frozen confirmatory run; 5 manuscript and adversarial review.
Before confirmatory: declare primary/secondary hypotheses, primary metric, test, effect size, multiplicity correction, dev/calibration/test partitions, handling of invalid outputs, go/no-go. Nothing is frozen yet.
Pilot: 200 items x 8 languages x 3 model families = 4,800 forward passes (teacher-forced option logprobs, answer-order counterbalanced, all logits cached). Models: Phi-4-mini (cached) + 2 more after disk is cleared + XLM-R reference.
