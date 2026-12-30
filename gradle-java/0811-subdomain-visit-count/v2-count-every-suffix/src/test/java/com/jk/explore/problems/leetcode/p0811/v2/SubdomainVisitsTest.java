package com.jk.explore.problems.leetcode.p0811.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

import static org.junit.jupiter.api.Assertions.*;

class SubdomainVisitsTest {

    private final SubdomainVisits solution = new SubdomainVisits();

    private Set<String> visits(String... in) {
        List<String> out = solution.subdomainVisits(in);
        Set<String> set = new HashSet<>(out);
        assertEquals(out.size(), set.size());
        return set;
    }

    @Test
    void examples() {
        assertEquals(Set.of("9001 leetcode.com", "9001 discuss.leetcode.com", "9001 com"), visits("9001 discuss.leetcode.com"));
        assertEquals(Set.of("901 mail.com", "50 yahoo.com", "900 google.mail.com", "5 wiki.org", "5 org", "1 intel.mail.com", "951 com"), visits("900 google.mail.com", "50 yahoo.com", "1 intel.mail.com", "5 wiki.org"));
    }
}
