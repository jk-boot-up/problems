package com.jk.explore.problems.leetcode.p2269.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class KBeautyTest {

    private final KBeauty solution = new KBeauty();

    @Test
    void examples() {
        assertEquals(2, solution.divisorSubstrings(240, 2));
        assertEquals(2, solution.divisorSubstrings(430043, 2));
        assertEquals(1, solution.divisorSubstrings(7, 1));
        assertEquals(1, solution.divisorSubstrings(1000000000, 10));
    }
}
