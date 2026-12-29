package com.jk.explore.problems.leetcode.p1394.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LuckyIntegerTest {

    private final LuckyInteger solution = new LuckyInteger();

    @Test
    void examples() {
        assertEquals(2, solution.findLucky(new int[]{2, 2, 3, 4}));
        assertEquals(3, solution.findLucky(new int[]{1, 2, 2, 3, 3, 3}));
        assertEquals(-1, solution.findLucky(new int[]{2, 2, 2, 3, 3}));
        assertEquals(-1, solution.findLucky(new int[]{500}));
    }
}
