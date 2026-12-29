package com.jk.explore.problems.leetcode.p1221.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class BalancedSplitTest {

    private final BalancedSplit solution = new BalancedSplit();

    @Test
    void examples() {
        assertEquals(4, solution.balancedStringSplit("RLRRLLRLRL"));
        assertEquals(2, solution.balancedStringSplit("RLRRRLLRLL"));
        assertEquals(1, solution.balancedStringSplit("LLLLRRRR"));
    }
}
