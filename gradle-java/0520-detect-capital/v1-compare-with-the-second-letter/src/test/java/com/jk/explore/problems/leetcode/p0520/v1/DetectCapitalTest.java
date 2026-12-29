package com.jk.explore.problems.leetcode.p0520.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DetectCapitalTest {

    private final DetectCapital solution = new DetectCapital();

    @Test
    void examples() {
        assertTrue(solution.detectCapitalUse("USA"));
        assertFalse(solution.detectCapitalUse("FlaG"));
        assertTrue(solution.detectCapitalUse("leetcode"));
        assertTrue(solution.detectCapitalUse("Google"));
        assertFalse(solution.detectCapitalUse("mL"));
    }
}
