package com.jk.explore.problems.leetcode.p2024.v1;

import java.util.*;

public class ExamConfusion {

    public int maxConsecutiveAnswers(String answerKey, int k) {
        int best = 0;
        for (int from = 0; from < answerKey.length(); from++) {
            int trues = 0, falses = 0;
            for (int i = from; i < answerKey.length(); i++) {
                if (answerKey.charAt(i) == 'T') trues++;
                else falses++;
                if (Math.min(trues, falses) > k) break;
                best = Math.max(best, i - from + 1);
            }
        }
        return best;
    }
}
