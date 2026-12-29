package com.jk.explore.problems.leetcode.p0935.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class KnightDialerTest {

    private final KnightDialer solution = new KnightDialer();

    @Test
    void examples() {
        assertEquals(10, solution.knightDialer(1));
        assertEquals(20, solution.knightDialer(2));
        assertEquals(46, solution.knightDialer(3));
        assertEquals(104, solution.knightDialer(4));
        assertEquals(136006598, solution.knightDialer(3131));
    }
}
