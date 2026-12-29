package com.jk.explore.problems.leetcode.p0488.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ZumaGameTest {

    private final ZumaGame solution = new ZumaGame();

    @Test
    void examples() {
        assertEquals(-1, solution.findMinStep("WRRBBW", "RB"));
        assertEquals(2, solution.findMinStep("WWRRBBWW", "WRBRW"));
        assertEquals(2, solution.findMinStep("G", "GGGGG"));
        assertEquals(2, solution.findMinStep("RRWWRRBBRR", "WB"));
        assertEquals(-1, solution.findMinStep("WWBBWBBWW", "BB"));
    }
}
