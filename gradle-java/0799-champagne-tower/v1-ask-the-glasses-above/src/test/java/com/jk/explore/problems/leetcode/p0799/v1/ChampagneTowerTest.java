package com.jk.explore.problems.leetcode.p0799.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ChampagneTowerTest {

    private final ChampagneTower solution = new ChampagneTower();

    @Test
    void examples() {
        assertEquals(0.0, solution.champagneTower(1, 1, 1), 1e-5);
        assertEquals(0.5, solution.champagneTower(2, 1, 1), 1e-5);
        assertEquals(1.0, solution.champagneTower(100000009, 33, 17), 1e-5);
        assertEquals(0.25, solution.champagneTower(4, 2, 0), 1e-5);
    }
}
