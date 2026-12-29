package com.jk.explore.problems.leetcode.p3151.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SpecialArrayTest {

    private final SpecialArray solution = new SpecialArray();

    @Test
    void examples() {
        assertTrue(solution.isArraySpecial(new int[]{1}));
        assertTrue(solution.isArraySpecial(new int[]{2, 1, 4}));
        assertFalse(solution.isArraySpecial(new int[]{4, 3, 1, 6}));
    }
}
