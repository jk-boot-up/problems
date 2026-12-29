package com.jk.explore.problems.leetcode.p0754.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ReachNumberTest {

    private final ReachNumber solution = new ReachNumber();

    @Test
    void examples() {
        assertEquals(3, solution.reachNumber(2));
        assertEquals(2, solution.reachNumber(3));
        assertEquals(1, solution.reachNumber(-1));
        assertEquals(5, solution.reachNumber(5));
        assertEquals(44723, solution.reachNumber(1000000000));
    }
}
