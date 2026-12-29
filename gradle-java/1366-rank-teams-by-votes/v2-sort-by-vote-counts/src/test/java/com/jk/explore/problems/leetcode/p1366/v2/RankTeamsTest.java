package com.jk.explore.problems.leetcode.p1366.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RankTeamsTest {

    private final RankTeams solution = new RankTeams();

    @Test
    void examples() {
        assertEquals("ACB", solution.rankTeams(new String[]{"ABC","ACB","ABC","ACB","ACB"}));
        assertEquals("XWYZ", solution.rankTeams(new String[]{"WXYZ","XYZW"}));
        assertEquals("ZMNAGUEDSJYLBOPHRQICWFXTVK", solution.rankTeams(new String[]{"ZMNAGUEDSJYLBOPHRQICWFXTVK"}));
        assertEquals("ABC", solution.rankTeams(new String[]{"BCA","CAB","CBA","ABC","ACB","BAC"}));
    }
}
