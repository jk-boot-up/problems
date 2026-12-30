package com.jk.explore.problems.leetcode.p2866.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class BeautifulTowersTest {

    private final BeautifulTowers solution = new BeautifulTowers();

    @Test
    void examples() {
        assertEquals(13L, solution.maximumSumOfHeights(List.of(5, 3, 4, 1, 1)));
        assertEquals(22L, solution.maximumSumOfHeights(List.of(6, 5, 3, 9, 2, 7)));
        assertEquals(18L, solution.maximumSumOfHeights(List.of(3, 2, 5, 5, 2, 3)));
        assertEquals(3000000000L, solution.maximumSumOfHeights(List.of(1000000000, 1000000000, 1000000000)));
    }
}
