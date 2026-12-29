package com.jk.explore.problems.leetcode.p0923.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ThreeSumMultiplicityTest {

    private final ThreeSumMultiplicity solution = new ThreeSumMultiplicity();

    @Test
    void examples() {
        assertEquals(20, solution.threeSumMulti(new int[]{1, 1, 2, 2, 3, 3, 4, 4, 5, 5}, 8));
        assertEquals(12, solution.threeSumMulti(new int[]{1, 1, 2, 2, 2, 2}, 5));
        assertEquals(1, solution.threeSumMulti(new int[]{2, 1, 3}, 6));
        assertEquals(4, solution.threeSumMulti(new int[]{0, 0, 0, 0}, 0));
    }
}
