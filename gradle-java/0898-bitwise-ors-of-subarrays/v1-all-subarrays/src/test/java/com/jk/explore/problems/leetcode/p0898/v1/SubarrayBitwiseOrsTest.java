package com.jk.explore.problems.leetcode.p0898.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SubarrayBitwiseOrsTest {

    private final SubarrayBitwiseOrs solution = new SubarrayBitwiseOrs();

    @Test
    void examples() {
        assertEquals(1, solution.subarrayBitwiseORs(new int[]{0}));
        assertEquals(3, solution.subarrayBitwiseORs(new int[]{1, 1, 2}));
        assertEquals(6, solution.subarrayBitwiseORs(new int[]{1, 2, 4}));
        assertEquals(6, solution.subarrayBitwiseORs(new int[]{3, 8, 4}));
    }
}
