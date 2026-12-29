package com.jk.explore.problems.leetcode.p0956.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class TallestBillboardTest {

    private final TallestBillboard solution = new TallestBillboard();

    @Test
    void examples() {
        assertEquals(6, solution.tallestBillboard(new int[]{1, 2, 3, 6}));
        assertEquals(10, solution.tallestBillboard(new int[]{1, 2, 3, 4, 5, 6}));
        assertEquals(0, solution.tallestBillboard(new int[]{1, 2}));
    }
}
