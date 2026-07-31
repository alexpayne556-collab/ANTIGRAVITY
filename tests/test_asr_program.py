import unittest
from engine.asr_program import evaluate_asr_program_8k, DECLARED_PAYOFF_SHAPE

class TestASRProgram(unittest.TestCase):
    def test_evaluate_asr_program_8k_detected(self):
        filing = "ResMed Inc. entered into an Accelerated Share Repurchase (ASR) agreement with Bank of America to buy back $245M of common stock."
        res = evaluate_asr_program_8k("RMD", filing, 32000.0, 219.75)
        self.assertTrue(res["ASR_DETECTED"])
        self.assertEqual(res["MECHANISM"], "BANK_VWAP_BUY_BID_FLOOR")
        self.assertEqual(res["DECLARED_PAYOFF_SHAPE"]["TARGET_HIT_RATE"], 0.75)

    def test_evaluate_asr_program_8k_not_detected(self):
        filing = "ResMed Inc. announced appointment of a new Vice President of Sales."
        res = evaluate_asr_program_8k("RMD", filing, 32000.0, 219.75)
        self.assertFalse(res["ASR_DETECTED"])

if __name__ == "__main__":
    unittest.main()
