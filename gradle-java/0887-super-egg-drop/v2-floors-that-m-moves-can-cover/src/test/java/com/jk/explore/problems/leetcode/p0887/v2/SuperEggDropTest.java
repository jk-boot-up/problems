package com.jk.explore.problems.leetcode.p0887.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SuperEggDropTest {

    private final SuperEggDrop solution = new SuperEggDrop();

    @Test
    void examples() {
        assertEquals(2, solution.superEggDrop(1, 2));
        assertEquals(3, solution.superEggDrop(2, 6));
        assertEquals(4, solution.superEggDrop(3, 14));
        assertEquals(14, solution.superEggDrop(2, 100));
        assertEquals(14, solution.superEggDrop(100, 10000));
    }
}
