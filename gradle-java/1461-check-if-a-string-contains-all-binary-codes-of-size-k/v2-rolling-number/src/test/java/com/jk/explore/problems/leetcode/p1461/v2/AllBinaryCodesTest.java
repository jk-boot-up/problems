package com.jk.explore.problems.leetcode.p1461.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class AllBinaryCodesTest {

    private final AllBinaryCodes solution = new AllBinaryCodes();

    @Test
    void examples() {
        assertTrue(solution.hasAllCodes("00110110", 2));
        assertTrue(solution.hasAllCodes("0110", 1));
        assertFalse(solution.hasAllCodes("0110", 2));
        assertFalse(solution.hasAllCodes("0", 20));
        assertFalse(solution.hasAllCodes("0000000000", 3));
    }
}
