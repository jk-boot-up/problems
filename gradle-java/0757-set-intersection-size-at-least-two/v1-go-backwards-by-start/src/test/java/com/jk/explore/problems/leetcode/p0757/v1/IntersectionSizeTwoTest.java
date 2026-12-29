package com.jk.explore.problems.leetcode.p0757.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class IntersectionSizeTwoTest {

    private final IntersectionSizeTwo solution = new IntersectionSizeTwo();

    @Test
    void examples() {
        assertEquals(5, solution.intersectionSizeTwo(new int[][]{{1, 3}, {3, 7}, {8, 9}}));
        assertEquals(3, solution.intersectionSizeTwo(new int[][]{{1, 3}, {1, 4}, {2, 5}, {3, 5}}));
        assertEquals(5, solution.intersectionSizeTwo(new int[][]{{1, 2}, {2, 3}, {2, 4}, {4, 5}}));
        assertEquals(2, solution.intersectionSizeTwo(new int[][]{{0, 1}}));
    }
}
