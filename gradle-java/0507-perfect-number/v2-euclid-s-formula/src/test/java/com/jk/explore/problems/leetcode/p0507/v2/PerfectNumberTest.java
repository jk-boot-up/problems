package com.jk.explore.problems.leetcode.p0507.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PerfectNumberTest {

    private final PerfectNumber solution = new PerfectNumber();

    @Test
    void examples() {
        assertTrue(solution.checkPerfectNumber(28));
        assertFalse(solution.checkPerfectNumber(7));
        assertTrue(solution.checkPerfectNumber(6));
        assertFalse(solution.checkPerfectNumber(1));
        assertTrue(solution.checkPerfectNumber(33550336));
        assertFalse(solution.checkPerfectNumber(99999999));
    }
}
