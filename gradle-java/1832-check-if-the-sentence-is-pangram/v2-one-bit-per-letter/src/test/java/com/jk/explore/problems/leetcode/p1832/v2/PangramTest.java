package com.jk.explore.problems.leetcode.p1832.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PangramTest {

    private final Pangram solution = new Pangram();

    @Test
    void examples() {
        assertTrue(solution.checkIfPangram("thequickbrownfoxjumpsoverthelazydog"));
        assertFalse(solution.checkIfPangram("leetcode"));
        assertTrue(solution.checkIfPangram("abcdefghijklmnopqrstuvwxyz"));
    }
}
