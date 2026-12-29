package com.jk.explore.problems.leetcode.p0860.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LemonadeChangeTest {

    private final LemonadeChange solution = new LemonadeChange();

    @Test
    void examples() {
        assertTrue(solution.lemonadeChange(new int[]{5, 5, 5, 10, 20}));
        assertFalse(solution.lemonadeChange(new int[]{5, 5, 10, 10, 20}));
        assertFalse(solution.lemonadeChange(new int[]{10}));
        assertTrue(solution.lemonadeChange(new int[]{5, 5, 5, 20}));
    }
}
