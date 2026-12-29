package com.jk.explore.problems.leetcode.p0765.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CouplesHoldingHandsTest {

    private final CouplesHoldingHands solution = new CouplesHoldingHands();

    @Test
    void examples() {
        assertEquals(1, solution.minSwapsCouples(new int[]{0, 2, 1, 3}));
        assertEquals(0, solution.minSwapsCouples(new int[]{3, 2, 0, 1}));
        assertEquals(2, solution.minSwapsCouples(new int[]{0, 2, 4, 1, 3, 5}));
    }
}
