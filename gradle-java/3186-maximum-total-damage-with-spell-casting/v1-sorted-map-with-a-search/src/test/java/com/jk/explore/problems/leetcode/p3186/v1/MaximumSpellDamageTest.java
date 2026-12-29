package com.jk.explore.problems.leetcode.p3186.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumSpellDamageTest {

    private final MaximumSpellDamage solution = new MaximumSpellDamage();

    @Test
    void examples() {
        assertEquals(6L, solution.maximumTotalDamage(new int[]{1, 1, 3, 4}));
        assertEquals(13L, solution.maximumTotalDamage(new int[]{7, 1, 6, 6}));
        assertEquals(3000000000L, solution.maximumTotalDamage(new int[]{1000000000, 1000000000, 1000000000}));
        assertEquals(26L, solution.maximumTotalDamage(new int[]{5, 9, 2, 10, 2, 1, 6, 6, 3}));
    }
}
