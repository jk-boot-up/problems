package com.jk.explore.problems.leetcode.p2680.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumOrTest {

    private final MaximumOr solution = new MaximumOr();

    @Test
    void examples() {
        assertEquals(30L, solution.maximumOr(new int[]{12, 9}, 1));
        assertEquals(35L, solution.maximumOr(new int[]{8, 1, 2}, 2));
        assertEquals(32768000000000L, solution.maximumOr(new int[]{1000000000}, 15));
    }
}
