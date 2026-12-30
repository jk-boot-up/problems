package com.jk.explore.problems.leetcode.p0811.v2;

import java.util.ArrayList;
import java.util.List;

public class SubdomainVisits {

    public List<String> subdomainVisits(String[] cpdomains) {
        MyHashMap<String, Integer> visits = new MyHashMap<>();
        for (String entry : cpdomains) {
            int space = entry.indexOf(' '), count = Integer.parseInt(entry.substring(0, space));
            for (int cut = space; cut >= 0; cut = entry.indexOf('.', cut + 1)) visits.merge(entry.substring(cut + 1), count, Integer::sum);
        }
        List<String> out = new ArrayList<>();
        for (String domain : visits.keys()) out.add(visits.get(domain) + " " + domain);
        return out;
    }
}
