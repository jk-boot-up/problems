package com.jk.explore.problems.leetcode.p1865.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class FindSumPairsTest {

    @Test
    void examples() {
        FindSumPairs p = new FindSumPairs(new int[]{1, 1, 2, 2, 2, 3}, new int[]{1, 4, 5, 2, 5, 4});
        assertEquals(8, p.count(7));
        p.add(3, 2);
        assertEquals(2, p.count(8));
        assertEquals(1, p.count(4));
        p.add(0, 1);
        p.add(1, 1);
        assertEquals(11, p.count(7));
    }
}
