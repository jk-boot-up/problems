package com.jk.explore.problems.leetcode.p2429.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinimizeXorTest {

    private final MinimizeXor solution = new MinimizeXor();

    @Test
    void examples() {
        assertEquals(3, solution.minimizeXor(3, 5));
        assertEquals(3, solution.minimizeXor(1, 12));
        assertEquals(24, solution.minimizeXor(25, 72));
        assertEquals(1000000000, solution.minimizeXor(1000000000, 1000000000));
        assertEquals(8, solution.minimizeXor(13, 1));
    }
}
