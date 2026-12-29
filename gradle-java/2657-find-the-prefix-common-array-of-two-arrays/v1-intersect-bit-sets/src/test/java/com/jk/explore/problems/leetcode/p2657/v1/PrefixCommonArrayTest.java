package com.jk.explore.problems.leetcode.p2657.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PrefixCommonArrayTest {

    private final PrefixCommonArray solution = new PrefixCommonArray();

    @Test
    void examples() {
        assertArrayEquals(new int[]{0, 2, 3, 4}, solution.findThePrefixCommonArray(new int[]{1, 3, 2, 4}, new int[]{3, 1, 2, 4}));
        assertArrayEquals(new int[]{0, 1, 3}, solution.findThePrefixCommonArray(new int[]{2, 3, 1}, new int[]{3, 1, 2}));
        assertArrayEquals(new int[]{1}, solution.findThePrefixCommonArray(new int[]{1}, new int[]{1}));
    }
}
