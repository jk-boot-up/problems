package com.jk.explore.problems.leetcode.p1760.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinimumBagLimitTest {

    private final MinimumBagLimit solution = new MinimumBagLimit();

    @Test
    void examples() {
        assertEquals(3, solution.minimumSize(new int[]{9}, 2));
        assertEquals(2, solution.minimumSize(new int[]{2, 4, 8, 2}, 4));
        assertEquals(7, solution.minimumSize(new int[]{7, 17}, 2));
        assertEquals(500000000, solution.minimumSize(new int[]{1000000000, 1000000000}, 2));
    }
}
