package com.jk.explore.problems.leetcode.p3477.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class FruitsIntoBasketsTest {

    private final FruitsIntoBaskets solution = new FruitsIntoBaskets();

    @Test
    void examples() {
        assertEquals(1, solution.numOfUnplacedFruits(new int[]{4, 2, 5}, new int[]{3, 5, 4}));
        assertEquals(0, solution.numOfUnplacedFruits(new int[]{3, 6, 1}, new int[]{6, 4, 7}));
        assertEquals(1, solution.numOfUnplacedFruits(new int[]{9}, new int[]{8}));
    }
}
