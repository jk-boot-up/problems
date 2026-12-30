package com.jk.explore.problems.leetcode.p1380.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class LuckyNumbersTest {

    private final LuckyNumbers solution = new LuckyNumbers();

    @Test
    void examples() {
        assertEquals(List.of(15), solution.luckyNumbers(new int[][]{{3, 7, 8}, {9, 11, 13}, {15, 16, 17}}));
        assertEquals(List.of(12), solution.luckyNumbers(new int[][]{{1, 10, 4, 2}, {9, 3, 8, 7}, {15, 16, 17, 12}}));
        assertEquals(List.of(7), solution.luckyNumbers(new int[][]{{7, 8}, {1, 2}}));
        assertEquals(List.of(), solution.luckyNumbers(new int[][]{{1, 4}, {3, 2}}));
    }
}
