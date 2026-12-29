package com.jk.explore.problems.leetcode.p2149.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RearrangeBySignTest {

    private final RearrangeBySign solution = new RearrangeBySign();

    @Test
    void examples() {
        assertArrayEquals(new int[]{3, -2, 1, -5, 2, -4}, solution.rearrangeArray(new int[]{3, 1, -2, -5, 2, -4}));
        assertArrayEquals(new int[]{1, -1}, solution.rearrangeArray(new int[]{-1, 1}));
        assertArrayEquals(new int[]{5, -1, 6, -2}, solution.rearrangeArray(new int[]{-1, -2, 5, 6}));
    }
}
