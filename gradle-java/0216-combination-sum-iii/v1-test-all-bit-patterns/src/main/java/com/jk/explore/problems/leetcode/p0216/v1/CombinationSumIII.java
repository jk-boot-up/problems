package com.jk.explore.problems.leetcode.p0216.v1;

import java.util.ArrayList;
import java.util.List;

public class CombinationSumIII {

    public List<List<Integer>> combinationSum3(int k, int n) {
        List<List<Integer>> out = new ArrayList<>();
        for (int mask = 511; mask > 0; mask--) {
            if (Integer.bitCount(mask) != k) continue;
            List<Integer> digits = new ArrayList<>();
            int sum = 0;
            for (int digit = 1; digit <= 9; digit++) {
                if ((mask >> (9 - digit) & 1) == 0) continue;
                digits.add(digit);
                sum += digit;
            }
            if (sum == n) out.add(digits);
        }
        return out;
    }
}
