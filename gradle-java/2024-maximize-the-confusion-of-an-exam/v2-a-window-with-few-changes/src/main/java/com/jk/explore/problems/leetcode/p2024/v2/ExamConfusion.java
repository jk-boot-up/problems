package com.jk.explore.problems.leetcode.p2024.v2;

import java.util.*;

public class ExamConfusion {

    public int maxConsecutiveAnswers(String answerKey, int k) {
        int trues = 0, falses = 0, from = 0, best = 0;
        for (int i = 0; i < answerKey.length(); i++) {
            if (answerKey.charAt(i) == 'T') trues++;
            else falses++;
            while (Math.min(trues, falses) > k) {
                if (answerKey.charAt(from++) == 'T') trues--;
                else falses--;
            }
            best = Math.max(best, i - from + 1);
        }
        return best;
    }
}
