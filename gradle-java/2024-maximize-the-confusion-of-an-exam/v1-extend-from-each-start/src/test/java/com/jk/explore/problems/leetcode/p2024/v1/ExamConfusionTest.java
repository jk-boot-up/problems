package com.jk.explore.problems.leetcode.p2024.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ExamConfusionTest {

    private final ExamConfusion solution = new ExamConfusion();

    @Test
    void examples() {
        assertEquals(4, solution.maxConsecutiveAnswers("TTFF", 2));
        assertEquals(3, solution.maxConsecutiveAnswers("TFFT", 1));
        assertEquals(5, solution.maxConsecutiveAnswers("TTFTTFTT", 1));
        assertEquals(1, solution.maxConsecutiveAnswers("F", 1));
    }
}
