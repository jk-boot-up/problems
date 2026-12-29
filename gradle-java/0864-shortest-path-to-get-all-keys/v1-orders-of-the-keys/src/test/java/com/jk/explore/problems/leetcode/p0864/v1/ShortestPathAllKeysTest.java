package com.jk.explore.problems.leetcode.p0864.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ShortestPathAllKeysTest {

    private final ShortestPathAllKeys solution = new ShortestPathAllKeys();

    @Test
    void examples() {
        assertEquals(8, solution.shortestPathAllKeys(new String[]{"@.a..","###.#","b.A.B"}));
        assertEquals(6, solution.shortestPathAllKeys(new String[]{"@..aA","..B#.","....b"}));
        assertEquals(-1, solution.shortestPathAllKeys(new String[]{"@Aa"}));
        assertEquals(1, solution.shortestPathAllKeys(new String[]{"@a"}));
    }
}
