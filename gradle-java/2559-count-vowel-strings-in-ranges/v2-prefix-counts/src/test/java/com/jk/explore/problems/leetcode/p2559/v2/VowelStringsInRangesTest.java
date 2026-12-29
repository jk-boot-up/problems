package com.jk.explore.problems.leetcode.p2559.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class VowelStringsInRangesTest {

    private final VowelStringsInRanges solution = new VowelStringsInRanges();

    @Test
    void examples() {
        assertArrayEquals(new int[]{2, 3, 0}, solution.vowelStrings(new String[]{"aba","bcb","ece","aa","e"}, new int[][]{{0, 2}, {1, 4}, {1, 1}}));
        assertArrayEquals(new int[]{3, 2, 1}, solution.vowelStrings(new String[]{"a","e","i"}, new int[][]{{0, 2}, {0, 1}, {2, 2}}));
    }
}
