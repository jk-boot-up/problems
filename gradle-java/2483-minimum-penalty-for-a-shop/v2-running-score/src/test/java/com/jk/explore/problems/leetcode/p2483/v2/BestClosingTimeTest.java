package com.jk.explore.problems.leetcode.p2483.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class BestClosingTimeTest {

    private final BestClosingTime solution = new BestClosingTime();

    @Test
    void examples() {
        assertEquals(2, solution.bestClosingTime("YYNY"));
        assertEquals(0, solution.bestClosingTime("NNNNN"));
        assertEquals(4, solution.bestClosingTime("YYYY"));
        assertEquals(5, solution.bestClosingTime("NYNYYN"));
    }
}
