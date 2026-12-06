# Devirtualized pseudocode — chain driver_14040e565

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040e565` |
| seed | `0x7cd18c35323904e6` |
| insns_emulated | `4000` |
| expected_insns | `1031` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7d08dd0546897a60` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 972 |
| raw mem_writes | 6937 |
| stmts after lifting | 7909 |
| constant-only writes before fold | 7123 |
| constant-only writes after fold  | 7123 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 6500 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x7d08dd05468963aa
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x7d08dd0546897a62
```

## CSE common sub-expressions

```
    t1 = (v3375 + v2054)
    t2 = (v5025 ^ v5021)
    t3 = (v5027 * v5021)
    t4 = (v5038 >> 0x3c)
    t5 = (v5047 >> 0x20)
    t6 = (v5049 >> (zext<64>(extract<7:0>(v5040)) & 0x3f))
    t7 = (v5065 ^ v5063)
    t8 = (v5069 * v5063)
    t9 = (v5080 >> 0x3c)
   t10 = (v5089 >> 0x20)
   t11 = (v5091 >> (zext<64>(extract<7:0>(v5082)) & 0x3f))
   t12 = (v5056 ^ v5034)
   t13 = (v5105 * v5021)
   t14 = (v5098 ^ v5076)
   t15 = (v5116 * v5063)
   t16 = (v5129 ^ v5127)
   t17 = (v5131 * v5127)
   t18 = (v5142 >> 0x3c)
   t19 = (v5151 >> 0x20)
   t20 = (v5153 >> (zext<64>(extract<7:0>(v5144)) & 0x3f))
   t21 = (v5160 ^ v5138)
   t22 = (v5167 * v5127)
   t23 = (v5174 ^ v5112)
   t24 = (v5187 ^ v5185)
   t25 = (v5189 * v5185)
   t26 = (v5200 >> 0x3c)
   t27 = (v5209 >> 0x20)
   t28 = (v5211 >> (zext<64>(extract<7:0>(v5202)) & 0x3f))
   t29 = (v5225 ^ v5178)
   t30 = (v5218 ^ v5196)
   t31 = (v5234 * v5185)
   t32 = (v5241 ^ v5112)
   t33 = (v5252 ^ v5245)
   t34 = (v5123 ^ v5112)
   t35 = (v5279 + v5261)
   t36 = (v5254 | v5227)
   t37 = concat(0x0, ((v5301 == 1) ? 0x1 : 0x0))
   t38 = (v5307 ^ v5305)
   t39 = (v5309 * v5305)
   t40 = (v5320 >> 0x3c)
   t41 = (v5329 >> 0x20)
   t42 = (v5331 >> (zext<64>(extract<7:0>(v5322)) & 0x3f))
   t43 = (v5338 ^ v5316)
   t44 = (v5345 * v5305)
   t45 = (v5352 ^ v5112)
   t46 = concat(0x0, ((v5378 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5424)
   t48 = (v5281 * v5425)
   t49 = (v5476 - v5472)
   t50 = (v5486 + v5478)
   t51 = (v5496 + v5472)
   t52 = (v5737 - v5500)
   t53 = (v5931 - v5500)
   t54 = (v5938 - v5751)
   t55 = (v6009 + v5959)
   t56 = (v6025 - v6023)
   t57 = (v6027 - v5500)
   t58 = (v6102 - v5500)
   t59 = (v6104 - v5946)
   t60 = (v6136 + v6128)
   t61 = (v6536 - v5500)
   t62 = (v6543 - v5751)
   t63 = (v6583 + v6575)
   t64 = (v5500 + v3413)
   t65 = (v6593 + v6023)
   t66 = (v6625 + v6617)
   t67 = (v6662 & v6658)
   t68 = (v6664 + v6664)
   t69 = (v6658 + v6660)
   t70 = (v6679 - v6671)
   t71 = (v6687 & v6697)
   t72 = (v6689 & v6697)
   t73 = (v6713 >> 0x24)
   t74 = (v6722 >> 0x23)
   t75 = zext<?>(v6731)
   t76 = (v6739 >> 0x3)
   t77 = concat(0x0, (((~(v6757) & ~(v6761)) == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v6782)
   t79 = zext<?>(v6798)
   t80 = zext<?>(v6801)
   t81 = zext<?>(v6810)
   t82 = zext<?>(v6819)
   t83 = (v6820 << 0x24)
   t84 = (v6828 | v6706)
   t85 = (v6844 & v6660)
   t86 = (v6846 + v6846)
   t87 = (v6842 + v6660)
   t88 = (v6861 - v6853)
   t89 = (v6873 >> 0x24)
   t90 = zext<?>(v6882)
   t91 = (v6890 | v3152)
   t92 = (v6910 - v6835)
   t93 = (v6892 * v6912)
   t94 = (v6835 + v6920)
   t95 = (v6954 - v6946)
   t96 = (v6968 & v6970)
   t97 = (v6863 & v6970)
   t98 = (v6842 >> 0x25)
   t99 = (v6993 >> 0x25)
  t100 = zext<?>(v7010)
  t101 = (v6865 & v6970)
  t102 = zext<?>(v7034)
  t103 = (v7035 << 0x25)
  t104 = (v7043 | v7019)
  t105 = (v6920 + v6964)
  t106 = (v6912 - v7057)
  t107 = (v6660 - v7050)
  t108 = (v7128 + v7050)
  t109 = (v7050 - v6946)
  t110 = (v7140 - v6964)
  t111 = (v6964 + v6946)
  t112 = (v7204 + v3390)
  t113 = concat(extract<63:8>(v7272), 0x0)
  t114 = (v7386 | v7393)
  t115 = (v7395 | v7249)
  t116 = (v7402 * v7413)
  t117 = (v7488 - v7490)
  t118 = (v7500 + v7490)
  t119 = (v7630 - v7623)
  t120 = (v7632 * v6892)
  t121 = (v7640 + v7623)
  t122 = (v7654 - v7644)
  t123 = (v7669 + v7661)
  t124 = -(v7644)
  t125 = (v7644 + v7681)
  t126 = (v7687 - v7681)
  t127 = (v7736 - v7734)
  t128 = (v7746 + v7738)
  t129 = (v7760 - v7734)
  t130 = (v7762 - v7756)
  t131 = (v7780 + v7778)
  t132 = (v7734 + v3413)
  t133 = (v7790 + v7756)
  t134 = (v7812 + v7804)
  t135 = (v7841 * v7393)
  t136 = (v7847 * v7393)
  t137 = (v7853 + v7849)
  t138 = (v7849 - v7863)
  t139 = (v7867 + v7875)
  t140 = (v7867 - v7879)
  t141 = (v7891 + v7883)
  t142 = (v7913 + v7905)
  t143 = (v7927 + v7875)
  t144 = (v7843 + v3467)
  t145 = (v7947 + v7863)
  t146 = (v7955 + v7879)
  t147 = (v7995 + v7987)
  t148 = (v7997 + v6639)
  t149 = extract<63:56>(v2048)
  t150 = extract<55:48>(v2048)
  t151 = extract<47:40>(v2048)
  t152 = extract<39:32>(v2048)
  t153 = extract<31:24>(v2048)
  t154 = extract<23:16>(v2048)
  t155 = extract<15:8>(v2048)
  t156 = extract<63:56>(v2050)
  t157 = extract<55:48>(v2050)
  t158 = extract<47:40>(v2050)
  t159 = extract<39:32>(v2050)
  t160 = extract<31:24>(v2050)
  t161 = extract<23:16>(v2050)
  t162 = extract<15:8>(v2050)
  t163 = extract<63:56>(v2054)
  t164 = extract<55:48>(v2054)
  t165 = extract<47:40>(v2054)
  t166 = extract<39:32>(v2054)
  t167 = extract<31:24>(v2054)
  t168 = extract<23:16>(v2054)
  t169 = extract<15:8>(v2054)
  t170 = extract<63:56>(v2058)
  t171 = extract<55:48>(v2058)
  t172 = extract<47:40>(v2058)
  t173 = extract<39:32>(v2058)
  t174 = extract<31:24>(v2058)
  t175 = extract<23:16>(v2058)
  t176 = extract<15:8>(v2058)
  t177 = extract<63:56>(v2056)
  t178 = extract<55:48>(v2056)
  t179 = extract<47:40>(v2056)
  t180 = extract<39:32>(v2056)
  t181 = extract<31:24>(v2056)
  t182 = extract<23:16>(v2056)
  t183 = extract<15:8>(v2056)
  t184 = extract<63:56>(v2051)
  t185 = extract<55:48>(v2051)
  t186 = extract<47:40>(v2051)
  t187 = extract<39:32>(v2051)
  t188 = extract<31:24>(v2051)
  t189 = extract<23:16>(v2051)
  t190 = extract<15:8>(v2051)
  t191 = extract<63:56>(v2053)
  t192 = extract<55:48>(v2053)
  t193 = extract<47:40>(v2053)
  t194 = extract<39:32>(v2053)
  t195 = extract<31:24>(v2053)
  t196 = extract<23:16>(v2053)
  t197 = extract<15:8>(v2053)
  t198 = extract<63:56>(v2055)
  t199 = extract<55:48>(v2055)
  t200 = extract<47:40>(v2055)
  t201 = extract<39:32>(v2055)
  t202 = extract<31:24>(v2055)
  t203 = extract<23:16>(v2055)
  t204 = extract<15:8>(v2055)
  t205 = extract<63:56>(v2057)
  t206 = extract<55:48>(v2057)
  t207 = extract<47:40>(v2057)
  t208 = extract<39:32>(v2057)
  t209 = extract<31:24>(v2057)
  t210 = extract<23:16>(v2057)
  t211 = extract<15:8>(v2057)
  t212 = extract<63:56>(v2403)
  t213 = extract<55:48>(v2403)
  t214 = extract<47:40>(v2403)
  t215 = extract<39:32>(v2403)
  t216 = extract<31:24>(v2403)
  t217 = extract<23:16>(v2403)
  t218 = extract<15:8>(v2403)
  t219 = extract<63:56>(v2059)
  t220 = extract<55:48>(v2059)
  t221 = extract<47:40>(v2059)
  t222 = extract<39:32>(v2059)
  t223 = extract<31:24>(v2059)
  t224 = extract<23:16>(v2059)
  t225 = extract<15:8>(v2059)
  t226 = extract<63:56>(v2049)
  t227 = extract<55:48>(v2049)
  t228 = extract<47:40>(v2049)
  t229 = extract<39:32>(v2049)
  t230 = extract<31:24>(v2049)
  t231 = extract<23:16>(v2049)
  t232 = extract<15:8>(v2049)
  t233 = extract<63:56>(v3390)
  t234 = extract<55:48>(v3390)
  t235 = extract<47:40>(v3390)
  t236 = extract<39:32>(v3390)
  t237 = extract<31:24>(v3390)
  t238 = extract<23:16>(v3390)
  t239 = extract<15:8>(v3390)
  t240 = extract<63:56>(v3426)
  t241 = extract<55:48>(v3426)
  t242 = extract<47:40>(v3426)
  t243 = extract<39:32>(v3426)
  t244 = extract<31:24>(v3426)
  t245 = extract<23:16>(v3426)
  t246 = extract<15:8>(v3426)
  t247 = extract<63:56>(v3452)
  t248 = extract<55:48>(v3452)
  t249 = extract<47:40>(v3452)
  t250 = extract<39:32>(v3452)
  t251 = extract<31:24>(v3452)
  t252 = extract<23:16>(v3452)
  t253 = extract<15:8>(v3452)
  t254 = extract<63:56>(v3480)
  t255 = extract<55:48>(v3480)
  t256 = extract<47:40>(v3480)
  t257 = extract<39:32>(v3480)
  t258 = extract<31:24>(v3480)
  t259 = extract<23:16>(v3480)
  t260 = extract<15:8>(v3480)
  t261 = extract<63:56>(v3493)
  t262 = extract<55:48>(v3493)
  t263 = extract<47:40>(v3493)
  t264 = extract<39:32>(v3493)
  t265 = extract<31:24>(v3493)
  t266 = extract<23:16>(v3493)
  t267 = extract<15:8>(v3493)
  t268 = extract<63:56>(v3506)
  t269 = extract<55:48>(v3506)
  t270 = extract<47:40>(v3506)
  t271 = extract<39:32>(v3506)
  t272 = extract<31:24>(v3506)
  t273 = extract<23:16>(v3506)
  t274 = extract<15:8>(v3506)
  t275 = extract<63:56>(v5261)
  t276 = extract<55:48>(v5261)
  t277 = extract<47:40>(v5261)
  t278 = extract<39:32>(v5261)
  t279 = extract<31:24>(v5261)
  t280 = extract<23:16>(v5261)
  t281 = extract<15:8>(v5261)
  t282 = (v5356 - v5363)
  t283 = (extract<31:0>(v5380) & extract<31:0>(v5303))
  t284 = extract<63:56>(v5425)
  t285 = extract<55:48>(v5425)
  t286 = extract<47:40>(v5425)
  t287 = extract<39:32>(v5425)
  t288 = extract<31:24>(v5424)
  t289 = extract<23:16>(v5424)
  t290 = extract<15:8>(v5424)
  t291 = extract<63:56>(v5751)
  t292 = extract<55:48>(v5751)
  t293 = extract<47:40>(v5751)
  t294 = extract<39:32>(v5751)
  t295 = extract<31:24>(v5751)
  t296 = extract<23:16>(v5751)
  t297 = extract<15:8>(v5751)
  t298 = extract<63:56>(v6639)
  t299 = extract<55:48>(v6639)
  t300 = extract<47:40>(v6639)
  t301 = extract<39:32>(v6639)
  t302 = extract<31:24>(v6639)
  t303 = extract<23:16>(v6639)
  t304 = extract<15:8>(v6639)
  t305 = (extract<31:0>(v6724) & 0x12fa416)
  t306 = (v6706 - v6699)
  t307 = (extract<31:0>(v6763) | v6731)
  t308 = (v6741 - 0x28d66973)
  t309 = extract<31:0>(v6715)
  t310 = (v6798 + zext<?>(v6792))
  t311 = (v6801 - v6782)
  t312 = (v6810 + 0x897d20b)
  t313 = (extract<31:0>(v6875) & extract<31:0>(v6715))
  t314 = extract<63:56>(v6892)
  t315 = extract<55:48>(v6892)
  t316 = extract<47:40>(v6892)
  t317 = extract<39:32>(v6892)
  t318 = extract<31:24>(v6892)
  t319 = extract<23:16>(v6892)
  t320 = extract<15:8>(v6892)
  t321 = (v6979 - v6972)
  t322 = ((extract<31:0>(v6995) + extract<31:0>(v6986)) + zext<?>(v7004))
  t323 = (v6979 - v7019)
  t324 = (v7010 - (v6882 + zext<?>(v7028)))
  t325 = extract<63:56>(v7318)
  t326 = extract<55:48>(v7318)
  t327 = extract<47:40>(v7318)
  t328 = extract<39:32>(v7318)
  t329 = extract<31:24>(v7318)
  t330 = extract<23:16>(v7318)
  t331 = extract<15:8>(v7318)
  t332 = extract<63:56>(v7190)
  t333 = extract<55:48>(v7190)
  t334 = extract<47:40>(v7190)
  t335 = extract<39:32>(v7190)
  t336 = extract<31:24>(v7190)
  t337 = extract<23:16>(v7190)
  t338 = extract<15:8>(v7190)
  t339 = extract<63:56>(v7276)
  t340 = extract<55:48>(v7276)
  t341 = extract<47:40>(v7276)
  t342 = extract<39:32>(v7276)
  t343 = extract<31:24>(v7276)
  t344 = extract<23:16>(v7276)
  t345 = extract<15:8>(v7276)
  t346 = extract<63:56>(v7132)
  t347 = extract<55:48>(v7132)
  t348 = extract<47:40>(v7132)
  t349 = extract<39:32>(v7132)
  t350 = extract<31:24>(v7132)
  t351 = extract<23:16>(v7132)
  t352 = extract<15:8>(v7132)
  t353 = extract<63:56>(v7434)
  t354 = extract<55:48>(v7434)
  t355 = extract<47:40>(v7434)
  t356 = extract<39:32>(v7434)
  t357 = extract<31:24>(v7434)
  t358 = extract<23:16>(v7434)
  t359 = extract<15:8>(v7434)
  t360 = extract<63:56>(v7512)
  t361 = extract<55:48>(v7512)
  t362 = extract<47:40>(v7512)
  t363 = extract<39:32>(v7512)
  t364 = extract<31:24>(v7512)
  t365 = extract<23:16>(v7512)
  t366 = extract<15:8>(v7512)
  t367 = extract<63:56>(v7715)
  t368 = extract<55:48>(v7715)
  t369 = extract<47:40>(v7715)
  t370 = extract<39:32>(v7715)
  t371 = extract<31:24>(v7715)
  t372 = extract<23:16>(v7715)
  t373 = extract<15:8>(v7715)
  t374 = extract<63:56>(v7822)
  t375 = extract<55:48>(v7822)
  t376 = extract<47:40>(v7822)
  t377 = extract<39:32>(v7822)
  t378 = extract<31:24>(v7822)
  t379 = extract<23:16>(v7822)
  t380 = extract<15:8>(v7822)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14013f788: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d73eab: mov rbp, rsp
    rbp = v2770;

    // 0x141d73eb5: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x141d73ec4: mov rdx, rax
    rdx = v2794;

    // 0x141d73ec7: sub rdx, r13
    rdx = v2796;

    // 0x141d73ed4: mov r8, r13
    r8 = v2792;

    // 0x141d73ed7: xor r8, rdi
    r8 = v2806;

    // 0x141d73ede: mov rcx, r8
    rcx = v2817;

    // 0x141d73ee5: mov rsi, r8
    rsi = v2817;

    // 0x141d73efc: mov r9, r13
    r9 = v2792;

    // 0x141d73eff: xor r9, r8
    r9 = v2853;

    // 0x141d73f06: mov rcx, r9
    rcx = v2864;

    // 0x141d73f0d: mov r10, r9
    r10 = v2864;

    // 0x141d73f48: mov r8, r13
    r8 = v2792;

    // 0x141d73f4b: xor r8, rsi
    r8 = v2944;

    // 0x141d73f52: mov rcx, r8
    rcx = v2955;

    // 0x141d73f59: mov r9, r8
    r9 = v2955;

    // 0x141d73f8d: or rcx, rdi
    rcx = v2924;

    // 0x141d73f9e: mov r8, r13
    r8 = v2792;

    // 0x141d73fa1: xor r8, rdi
    r8 = v3058;

    // 0x141d73fa8: mov rcx, r8
    rcx = v3069;

    // 0x141d73faf: mov r9, r8
    r9 = v3069;

    // 0x141d73fb9: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141d73fef: imul rdx, rcx
    rdx = v2798;

    // 0x141d73ff3: mov r14, rcx
    r14 = v3152;

    // 0x141d7401e: mov r15, rsi
    r15 = v3207;

    // 0x141d7402f: mov r8, r13
    r8 = v2792;

    // 0x141d74032: xor r8, rsi
    r8 = v3222;

    // 0x141d74039: mov rcx, r8
    rcx = v3233;

    // 0x141d74040: mov rdi, r8
    rdi = v3233;

    // 0x141d74054: mov r10, r13
    r10 = v2792;

    // 0x141d74057: xor r10, r9
    r10 = v3262;

    // 0x141d7405e: mov rcx, r10
    rcx = v3273;

    // 0x141d74065: mov r11, r10
    r11 = v3273;

    // 0x141d7409b: mov rsi, rcx
    rsi = v3351;

    // 0x141d7409e: sub rsi, r13
    rsi = v3353;

    // 0x141d740a4: lea rdi, [rdx + r13]
    rdi = v3159;

    // 0x141d740bd: add rdx, qword ptr [r12 + 0x50]
    rdx = t1;

    // 0x141d740c9: imul rsi, r15
    rsi = v3363;

    // 0x141d740cd: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141d740d8: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141d740ed: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141d740fc: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141d74104: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141d74113: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141d74122: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141d7412e: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141d74183: mov r8, r9
    r8 = v3465;

    // 0x141d7418a: mov rdi, r9
    rdi = v3465;

    // 0x141d741b8: mov rcx, rax
    rcx = v3657;

    // 0x141d741cb: imul rsi, r14
    rsi = v3677;

    // 0x141d7421f: mov r11, r12
    r11 = v3646;

    // 0x141d74222: xor r11, rdi
    r11 = v3767;

    // 0x141d74229: mov rcx, r11
    rcx = v3778;

    // 0x141d74230: mov rax, r11
    rax = v3778;

    // 0x141d74244: mov r15, r12
    r15 = v3646;

    // 0x141d74247: xor r15, r14
    r15 = v3807;

    // 0x141d7424e: mov rcx, r15
    rcx = v3818;

    // 0x141d74255: mov rdx, r15
    rdx = v3818;

    // 0x141d7428e: mov r11, r12
    r11 = v3646;

    // 0x141d74291: xor r11, rax
    r11 = v3885;

    // 0x141d74298: mov rcx, r11
    rcx = v3907;

    // 0x141d7429f: mov r14, r11
    r14 = v3907;

    // 0x141d742c4: imul r8, qword ptr [rbp - 0x28]
    r8 = v3732;

    // 0x141d742cb: or rcx, rdi
    rcx = v3878;

    // 0x141d742db: xor r12, rdi
    r12 = v3994;

    // 0x141d742e2: mov rcx, r12
    rcx = v4003;

    // 0x141d742e9: mov r14, r12
    r14 = v4003;

    // 0x141d7432c: imul rbx, rcx
    rbx = v3759;

    // 0x141d74342: add r9, rax
    r9 = v4136;

    // 0x141d74349: mov rsi, r13
    rsi = v2792;

    // 0x141d7435a: mov rax, rsi
    rax = v4169;

    // 0x141d74360: mov r8, rax
    r8 = v4180;

    // 0x141d74379: mov rax, r13
    rax = v2792;

    // 0x141d74395: mov rsi, rax
    rsi = v4240;

    // 0x141d743ac: add rsi, r8
    rsi = v4185;

    // 0x141d743b1: mov r11, rdx
    r11 = v4283;

    // 0x141d743dc: mov rdx, rsi
    rdx = v4275;

    // 0x141d743e3: mov r9, rsi
    r9 = v4275;

    // 0x141d74431: mov rcx, rsi
    rcx = v4275;

    // 0x141d74441: mov r11, rsi
    r11 = v4275;

    // 0x141d744c2: mov rdi, rsi
    rdi = v4275;

    // 0x141d744c9: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4283;

    // 0x141d7451f: btr r8, 0x3f
    r8 = v4718;

    // 0x141d74524: or r8, rax
    r8 = v4887;

    // 0x141d7452b: mov rax, qword ptr [rbp - 0x98]
    rax = v3467;

    // 0x141d74532: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4257;

    // 0x141d74553: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3098;

    // 0x141d7455d: mov r11, qword ptr [rbp - 0x28]
    r11 = v3207;

    // 0x141d74561: imul rdx, r11
    rdx = v4929;

    // 0x141d7458a: add rax, rsi
    rax = v4990;

    // 0x141d7459e: mov r9, qword ptr [rbp - 0x70]
    r9 = v3493;

    // 0x141d745a2: mov rsi, r9
    rsi = v5023;

    // 0x141d745a5: xor rsi, rdx
    rsi = t2;

    // 0x141d745a8: imul rsi, rdx
    rsi = t3;

    // 0x141d745ac: mov rcx, rsi
    rcx = v5034;

    // 0x141d745af: shr rcx, 0x3c
    rcx = t4;

    // 0x141d745b3: mov rax, rsi
    rax = v5034;

    // 0x141d745b6: shr rax, 0x20
    rax = t5;

    // 0x141d745ba: shr rax, cl
    rax = t6;

    // 0x141d745c7: mov r8, r9
    r8 = v5023;

    // 0x141d745ca: mov r10, r9
    r10 = v5023;

    // 0x141d745cd: xor r8, rdi
    r8 = t7;

    // 0x141d745d0: imul r8, rdi
    r8 = t8;

    // 0x141d745d4: mov rcx, r8
    rcx = v5076;

    // 0x141d745d7: shr rcx, 0x3c
    rcx = t9;

    // 0x141d745db: mov r9, r8
    r9 = v5076;

    // 0x141d745de: shr r9, 0x20
    r9 = t10;

    // 0x141d745e2: shr r9, cl
    r9 = t11;

    // 0x141d745e5: xor rax, rsi
    rax = t12;

    // 0x141d745e8: imul rax, rdx
    rax = t13;

    // 0x141d745ec: xor r9, r8
    r9 = t14;

    // 0x141d745ef: imul r9, rdi
    r9 = t15;

    // 0x141d745fd: mov rdi, r10
    rdi = v5067;

    // 0x141d74600: xor rdi, rsi
    rdi = t16;

    // 0x141d74603: imul rdi, rsi
    rdi = t17;

    // 0x141d74607: mov rcx, rdi
    rcx = v5138;

    // 0x141d7460a: shr rcx, 0x3c
    rcx = t18;

    // 0x141d7460e: mov rdx, rdi
    rdx = v5138;

    // 0x141d74611: shr rdx, 0x20
    rdx = t19;

    // 0x141d74615: shr rdx, cl
    rdx = t20;

    // 0x141d74618: xor rdx, rdi
    rdx = t21;

    // 0x141d7461b: imul rdx, rsi
    rdx = t22;

    // 0x141d7461f: xor rdx, rax
    rdx = t23;

    // 0x141d7462c: mov rdi, r10
    rdi = v5067;

    // 0x141d7462f: xor rdi, rsi
    rdi = t24;

    // 0x141d74632: imul rdi, rsi
    rdi = t25;

    // 0x141d74636: mov rcx, rdi
    rcx = v5196;

    // 0x141d74639: shr rcx, 0x3c
    rcx = t26;

    // 0x141d7463d: mov r8, rdi
    r8 = v5196;

    // 0x141d74640: shr r8, 0x20
    r8 = t27;

    // 0x141d74644: shr r8, cl
    r8 = t28;

    // 0x141d74651: xor rcx, rdx
    rcx = t29;

    // 0x141d74654: xor r8, rdi
    r8 = t30;

    // 0x141d74657: imul r8, rsi
    r8 = t31;

    // 0x141d7465b: xor r8, rax
    r8 = t32;

    // 0x141d74668: xor rdi, r8
    rdi = t33;

    // 0x141d7466b: xor r9, rax
    r9 = t34;

    // 0x141d7467c: add rdx, r9
    rdx = t35;

    // 0x141d74681: or rdi, rcx
    rdi = t36;

    // 0x141d74684: sete sil
    rsi = t37;

    // 0x141d74692: mov r8, r10
    r8 = v5067;

    // 0x141d74695: xor r8, rdi
    r8 = t38;

    // 0x141d74698: imul r8, rdi
    r8 = t39;

    // 0x141d7469c: mov rcx, r8
    rcx = v5316;

    // 0x141d7469f: shr rcx, 0x3c
    rcx = t40;

    // 0x141d746a3: mov r9, r8
    r9 = v5316;

    // 0x141d746a6: shr r9, 0x20
    r9 = t41;

    // 0x141d746aa: shr r9, cl
    r9 = t42;

    // 0x141d746ad: xor r9, r8
    r9 = t43;

    // 0x141d746b0: imul r9, rdi
    r9 = t44;

    // 0x141d746b4: xor r9, rax
    r9 = t45;

    // 0x141d746c7: sete r8b
    r8 = t46;

    // 0x141d746d5: mov r10, qword ptr [rbp - 0x80]
    r10 = v2792;

    // 0x141d746d9: mov rdi, r10
    rdi = v5384;

    // 0x141d746dc: xor rdi, rax
    rdi = v5382;

    // 0x141d746e3: mov rcx, rdi
    rcx = v5395;

    // 0x141d746ea: mov r9, rdi
    r9 = v5395;

    // 0x141d746f4: and r8d, esi
    r8 = t47;

    // 0x141d7470a: imul rdx, r8
    rdx = t48;

    // 0x141d7470e: mov rax, r9
    rax = v5454;

    // 0x141d74711: sub rax, rdx
    rax = t49;

    // 0x141d7471e: add rdi, rax
    rdi = t50;

    // 0x141d74721: imul rdi, qword ptr [rbp - 0x78]
    rdi = v5488;

    // 0x141d74726: add rdi, rdx
    rdi = t51;

    // 0x141d74733: mov r8, r10
    r8 = v5384;

    // 0x141d74736: xor r8, rsi
    r8 = v5508;

    // 0x141d7473d: mov rcx, r8
    rcx = v5519;

    // 0x141d74744: mov rax, r8
    rax = v5519;

    // 0x141d74758: mov r15, r10
    r15 = v5384;

    // 0x141d7475b: xor r10, r9
    r10 = v5548;

    // 0x141d74762: mov rcx, r10
    rcx = v5559;

    // 0x141d74769: mov rdx, r10
    rdx = v5559;

    // 0x141d74791: mov r12, rcx
    r12 = v5619;

    // 0x141d747a5: mov rsi, r15
    rsi = v5550;

    // 0x141d747a8: xor rsi, rax
    rsi = v5639;

    // 0x141d747af: mov rcx, rsi
    rcx = v5650;

    // 0x141d747b6: mov r8, rsi
    r8 = v5650;

    // 0x141d747f4: sub rsi, rdi
    rsi = t52;

    // 0x141d747f7: imul rsi, rax
    rsi = v5739;

    // 0x141d747fb: mov r10, rsi
    r10 = v5747;

    // 0x141d747fe: mov rax, r12
    rax = v5626;

    // 0x141d74811: mov r8, r15
    r8 = v5550;

    // 0x141d74814: xor r8, rsi
    r8 = v5764;

    // 0x141d7481b: mov rcx, r8
    rcx = v5775;

    // 0x141d74822: mov r9, r8
    r9 = v5775;

    // 0x141d74829: shr r9, cl
    r9 = v5790;

    // 0x141d74852: mov r9, rax
    r9 = v5856;

    // 0x141d7485f: mov r8, r15
    r8 = v5550;

    // 0x141d74862: xor r8, rsi
    r8 = v5860;

    // 0x141d74869: mov rcx, r8
    rcx = v5871;

    // 0x141d74870: mov rax, r8
    rax = v5871;

    // 0x141d7488f: sub rax, rdi
    rax = t53;

    // 0x141d74892: mov r14, r10
    r14 = v5751;

    // 0x141d7489c: sub rax, r10
    rax = t54;

    // 0x141d748a9: mov r8, qword ptr [rbp - 0x88]
    r8 = v3646;

    // 0x141d748b0: mov rsi, r8
    rsi = v5969;

    // 0x141d748b3: xor rsi, rdx
    rsi = v5967;

    // 0x141d748ba: mov rcx, rsi
    rcx = v5980;

    // 0x141d748c1: mov r11, rsi
    r11 = v5980;

    // 0x141d748d5: add r13, rax
    r13 = t55;

    // 0x141d748dc: lea r12, [r10 + r13]
    r12 = v5751;

    // 0x141d748ea: sub r10, r12
    r10 = t56;

    // 0x141d748ed: sub r10, rdi
    r10 = t57;

    // 0x141d748f0: mov rcx, r11
    rcx = v6002;

    // 0x141d74902: mov r11, qword ptr [rbp - 0x18]
    r11 = v3579;

    // 0x141d74919: mov rax, rcx
    rax = v6056;

    // 0x141d7491c: sub rax, rdi
    rax = t58;

    // 0x141d7491f: sub rax, r14
    rax = t59;

    // 0x141d74922: sub rax, r13
    rax = v6112;

    // 0x141d74925: sub rax, r10
    rax = v6120;

    // 0x141d74932: add r14, rax
    r14 = t60;

    // 0x141d7493f: mov rsi, r8
    rsi = v5969;

    // 0x141d74942: mov r9, r8
    r9 = v5969;

    // 0x141d74945: xor rsi, r15
    rsi = v6146;

    // 0x141d7494c: mov rcx, rsi
    rcx = v6159;

    // 0x141d74953: mov rbx, rsi
    rbx = v6159;

    // 0x141d74967: mov rax, r9
    rax = v6150;

    // 0x141d7496a: xor rax, r8
    rax = v6188;

    // 0x141d74971: mov rcx, rax
    rcx = v6199;

    // 0x141d74978: mov rdx, rax
    rdx = v6199;

    // 0x141d74990: mov rax, qword ptr [rbp - 0x40]
    rax = v4064;

    // 0x141d749c2: mov r8, r9
    r8 = v6150;

    // 0x141d749c5: xor r8, rax
    r8 = v6307;

    // 0x141d749cc: mov rcx, r8
    rcx = v6318;

    // 0x141d749d3: mov r11, r8
    r11 = v6318;

    // 0x141d74a03: mov rbx, r9
    rbx = v6150;

    // 0x141d74a06: mov r15, r9
    r15 = v6150;

    // 0x141d74a09: xor rbx, r8
    rbx = v6384;

    // 0x141d74a10: mov rcx, rbx
    rcx = v6397;

    // 0x141d74a17: mov r11, rbx
    r11 = v6397;

    // 0x141d74a44: mov r9, rcx
    r9 = v6465;

    // 0x141d74a55: mov rsi, r15
    rsi = v6388;

    // 0x141d74a58: xor rsi, rax
    rsi = v6485;

    // 0x141d74a5f: mov rcx, rsi
    rcx = v6496;

    // 0x141d74a66: mov r8, rsi
    r8 = v6496;

    // 0x141d74a7a: sub r8, rdi
    r8 = t61;

    // 0x141d74a7d: sub r8, qword ptr [rbp - 0xa0]
    r8 = t62;

    // 0x141d74a84: sub r8, r13
    r8 = v6551;

    // 0x141d74a87: sub r8, r10
    r8 = v6559;

    // 0x141d74a8a: sub r8, r14
    r8 = v6567;

    // 0x141d74a97: add rax, r8
    rax = t63;

    // 0x141d74a9a: add rdi, qword ptr [rbp - 0x90]
    rdi = t64;

    // 0x141d74aa1: add rdi, r12
    rdi = t65;

    // 0x141d74aa4: add rdi, r10
    rdi = v6601;

    // 0x141d74aa7: add rdi, r14
    rdi = v6609;

    // 0x141d74ab4: add rcx, rdi
    rcx = t66;

    // 0x141d74abb: add rcx, rax
    rcx = v6627;

    // 0x141d74acc: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3452;

    // 0x141d74ad3: mov rax, rbx
    rax = v6660;

    // 0x141d74ad6: and rax, rdx
    rax = t67;

    // 0x141d74ad9: add rax, rax
    rax = t68;

    // 0x141d74adc: add rdx, rbx
    rdx = t69;

    // 0x141d74adf: mov rsi, rdx
    rsi = v6679;

    // 0x141d74ae2: sub rdx, rax
    rdx = t70;

    // 0x141d74aef: and rsi, rax
    rsi = t71;

    // 0x141d74af2: and rdx, rax
    rdx = t72;

    // 0x141d74af5: mov rax, rbx
    rax = v6660;

    // 0x141d74af8: shr rax, 0x24
    rax = t73;

    // 0x141d74afc: mov rdi, rbx
    rdi = v6660;

    // 0x141d74aff: shr rdi, 0x23
    rdi = t74;

    // 0x141d74b03: and edi, 0x12fa416
    rdi = t75;

    // 0x141d74b09: mov r8, rsi
    r8 = v6699;

    // 0x141d74b0c: shr r8, 3
    r8 = t76;

    // 0x141d74b16: seta r9b
    r9 = t77;

    // 0x141d74b24: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4148;

    // 0x141d74b28: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5002;

    // 0x141d74b33: or r9d, edi
    r9 = t78;

    // 0x141d74b3d: mov edi, eax
    rdi = t79;

    // 0x141d74b3f: adc edi, 0
    rdi = t80;

    // 0x141d74b42: sub edi, r9d
    rdi = t81;

    // 0x141d74b45: add edi, 0x897d20b
    rdi = t82;

    // 0x141d74b4b: shl rdi, 0x24
    rdi = t83;

    // 0x141d74b4f: or rdi, rdx
    rdi = t84;

    // 0x141d74b52: mov r15, qword ptr [rbp - 0x70]
    r15 = v3493;

    // 0x141d74b56: mov rdx, r15
    rdx = v6842;

    // 0x141d74b59: and rdx, rbx
    rdx = t85;

    // 0x141d74b5c: add rdx, rdx
    rdx = t86;

    // 0x141d74b5f: lea rsi, [r15 + rbx]
    rsi = t87;

    // 0x141d74b63: mov r13, rsi
    r13 = v6861;

    // 0x141d74b66: sub rsi, rdx
    rsi = t88;

    // 0x141d74b69: mov r11, r15
    r11 = v6842;

    // 0x141d74b6c: shr r11, 0x24
    r11 = t89;

    // 0x141d74b70: and r11d, eax
    r11 = t90;

    // 0x141d74b73: mov r8, qword ptr [rbp - 0x10]
    r8 = v5425;

    // 0x141d74b77: or r8, qword ptr [rbp - 0x78]
    r8 = t91;

    // 0x141d74b7f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3426;

    // 0x141d74b83: sub rdx, rdi
    rdx = t92;

    // 0x141d74b86: imul r8, rdx
    r8 = t93;

    // 0x141d74b8a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5902;

    // 0x141d74b8e: mov r14, qword ptr [rbp - 0xb0]
    r14 = v5719;

    // 0x141d74b95: or rcx, r14
    rcx = v6926;

    // 0x141d74b9c: add rdi, r8
    rdi = t94;

    // 0x141d74b9f: mov r12, rbx
    r12 = v6660;

    // 0x141d74ba2: sub r12, rdi
    r12 = t95;

    // 0x141d74ba5: imul r12, rcx
    r12 = v6956;

    // 0x141d74ba9: mov rax, r15
    rax = v6842;

    // 0x141d74bb6: and rax, rcx
    rax = t96;

    // 0x141d74bb9: and r13, rcx
    r13 = t97;

    // 0x141d74bbc: shr r15, 0x25
    r15 = t98;

    // 0x141d74bc0: mov r9, rbx
    r9 = v6660;

    // 0x141d74bc3: shr r9, 0x25
    r9 = t99;

    // 0x141d74bca: adc r9d, r15d
    r9 = t100;

    // 0x141d74bcd: and rsi, rcx
    rsi = t101;

    // 0x141d74bd3: sbb r9d, r11d
    r9 = t102;

    // 0x141d74bd6: shl r9, 0x25
    r9 = t103;

    // 0x141d74bda: or r9, rsi
    r9 = t104;

    // 0x141d74bdd: add r8, r12
    r8 = t105;

    // 0x141d74be0: sub rdx, r8
    rdx = t106;

    // 0x141d74be3: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3098;

    // 0x141d74bf7: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3549;

    // 0x141d74bfe: or r10, rsi
    r10 = v7095;

    // 0x141d74c01: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6465;

    // 0x141d74c05: or rsi, qword ptr [rbp - 0x40]
    rsi = v6252;

    // 0x141d74c09: sub rbx, r9
    rbx = t107;

    // 0x141d74c0c: or r10, rsi
    r10 = v7097;

    // 0x141d74c0f: imul r10, rbx
    r10 = v7113;

    // 0x141d74c13: add r10, r9
    r10 = t108;

    // 0x141d74c16: sub r9, rdi
    r9 = t109;

    // 0x141d74c19: sub r9, r12
    r9 = t110;

    // 0x141d74c1c: add r12, rdi
    r12 = t111;

    // 0x141d74c1f: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v6085;

    // 0x141d74c2a: sub rdx, r9
    rdx = v7065;

    // 0x141d74c2d: add r12, r9
    r12 = v7156;

    // 0x141d74c34: add r12, rdx
    r12 = v7178;

    // 0x141d74c53: add r8, qword ptr [rbp - 0xf0]
    r8 = t112;

    // 0x141d74c5a: mov r9, qword ptr [rbp - 0x130]
    r9 = v2931;

    // 0x141d74c61: or r9, qword ptr [rbp - 0x128]
    r9 = v3029;

    // 0x141d74c68: mov r11, qword ptr [rbp - 0x118]
    r11 = v3135;

    // 0x141d74c6f: or r11, r9
    r11 = v7216;

    // 0x141d74c7f: or r14, rbx
    r14 = v6926;

    // 0x141d74c82: or r14, rsi
    r14 = v7242;

    // 0x141d74c85: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5902;

    // 0x141d74c89: or r11, rcx
    r11 = v7256;

    // 0x141d74c8c: or r11, r14
    r11 = v7249;

    // 0x141d74c8f: imul r8, r11
    r8 = v7206;

    // 0x141d74c93: add r9, r8
    r9 = v7272;

    // 0x141d74c96: mov rax, qword ptr [rbp - 0xb8]
    rax = v5838;

    // 0x141d74ca4: or rsi, rbx
    rsi = v7164;

    // 0x141d74ca7: mov r8b, byte ptr [rbp - 1]
    r8 = t113;

    // 0x141d74cb5: mov rax, qword ptr [rbp - 0xd8]
    rax = v2673;

    // 0x141d74cbc: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6639;

    // 0x141d74cd2: mov r12, rax
    r12 = v7316;

    // 0x141d74cdf: mov r10, qword ptr [rbp - 0x78]
    r10 = v3152;

    // 0x141d74ce3: mov r9, rcx
    r9 = v7256;

    // 0x141d74ce6: or r9, r10
    r9 = v7382;

    // 0x141d74ce9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5425;

    // 0x141d74ced: or r9, rcx
    r9 = t114;

    // 0x141d74cf0: or r9, r14
    r9 = t115;

    // 0x141d74cf3: mov r8, qword ptr [rbp - 0x100]
    r8 = v3480;

    // 0x141d74cfa: mov rax, qword ptr [rbp - 0x80]
    rax = v2792;

    // 0x141d74cfe: sub r8, rax
    r8 = v7409;

    // 0x141d74d01: imul r9, r8
    r9 = t116;

    // 0x141d74d09: or rdi, rsi
    rdi = v7293;

    // 0x141d74d0c: add r9, rax
    r9 = v7421;

    // 0x141d74d0f: mov r8, rax
    r8 = v7411;

    // 0x141d74d12: mov rax, qword ptr [rbp - 0x60]
    rax = v4889;

    // 0x141d74d1d: add r8, rax
    r8 = v7444;

    // 0x141d74d30: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3493;

    // 0x141d74d34: mov r8, qword ptr [rbp - 0x110]
    r8 = v3439;

    // 0x141d74d3b: sub rdi, r8
    rdi = t117;

    // 0x141d74d3e: imul rdi, r11
    rdi = v7492;

    // 0x141d74d42: add rdi, r8
    rdi = t118;

    // 0x141d74d45: mov r11, rdi
    r11 = v7504;

    // 0x141d74d48: mov r14, qword ptr [rbp - 0x108]
    r14 = v3519;

    // 0x141d74d7b: or r14, rdi
    r14 = v7525;

    // 0x141d74d9b: or r8, r9
    r8 = v7558;

    // 0x141d74d9e: mov r9, qword ptr [rbp - 0x120]
    r9 = v3506;

    // 0x141d74da5: sub r9, r8
    r9 = t119;

    // 0x141d74da8: imul r9, qword ptr [rbp - 0x20]
    r9 = t120;

    // 0x141d74dad: add r9, r8
    r9 = t121;

    // 0x141d74dbe: sub rdx, r9
    rdx = t122;

    // 0x141d74dcb: add rdi, rdx
    rdi = t123;

    // 0x141d74dce: mov r14, qword ptr [rbp - 0x68]
    r14 = v6928;

    // 0x141d74dd2: imul rdi, r14
    rdi = v7671;

    // 0x141d74dd6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3646;

    // 0x141d74ddd: sub rdx, r9
    rdx = t124;

    // 0x141d74de0: add r9, rdi
    r9 = t125;

    // 0x141d74de3: sub rdx, rdi
    rdx = t126;

    // 0x141d74dea: add rdx, r9
    rdx = v7695;

    // 0x141d74df5: mov rax, qword ptr [rbp - 0x58]
    rax = v5261;

    // 0x141d74df9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5454;

    // 0x141d74dfd: sub rsi, rax
    rsi = t127;

    // 0x141d74e0a: add rdx, rsi
    rdx = t128;

    // 0x141d74e0d: imul rdx, r10
    rdx = v7748;

    // 0x141d74e11: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6056;

    // 0x141d74e15: sub rsi, rax
    rsi = t129;

    // 0x141d74e18: sub rsi, rdx
    rsi = t130;

    // 0x141d74e1b: mov rdi, rsi
    rdi = v7770;

    // 0x141d74e28: add rsi, rdi
    rsi = t131;

    // 0x141d74e2b: add rax, qword ptr [rbp - 0x90]
    rax = t132;

    // 0x141d74e32: mov r11, qword ptr [rbp - 0x40]
    r11 = v6252;

    // 0x141d74e3a: add rax, rdx
    rax = t133;

    // 0x141d74e47: add rdx, rax
    rdx = t134;

    // 0x141d74e4a: add rdx, rsi
    rdx = v7814;

    // 0x141d74e5f: imul rdx, rcx
    rdx = t135;

    // 0x141d74e6d: imul rsi, rcx
    rsi = t136;

    // 0x141d74e7b: add rdi, rsi
    rdi = t137;

    // 0x141d74e7e: imul rdi, r10
    rdi = v7855;

    // 0x141d74e82: sub rsi, rdi
    rsi = t138;

    // 0x141d74e8f: lea r9, [rsi + r8]
    r9 = t139;

    // 0x141d74e93: imul r9, r14
    r9 = v7877;

    // 0x141d74e97: sub rsi, r9
    rsi = t140;

    // 0x141d74ea4: add rax, rsi
    rax = t141;

    // 0x141d74eab: sub rsi, rax
    rsi = v7883;

    // 0x141d74eb8: add r10, rsi
    r10 = t142;

    // 0x141d74ebf: sub rsi, r10
    rsi = v7905;

    // 0x141d74ec2: add rsi, r8
    rsi = t143;

    // 0x141d74eca: add rdx, qword ptr [rbp - 0x98]
    rdx = t144;

    // 0x141d74ed1: add rdx, rdi
    rdx = t145;

    // 0x141d74ed4: add rdx, r9
    rdx = t146;

    // 0x141d74ed7: add rdx, rax
    rdx = v7963;

    // 0x141d74eda: add rdx, r10
    rdx = v7971;

    // 0x141d74edd: add rdx, rsi
    rdx = v7979;

    // 0x141d74eea: add rax, rdx
    rax = t147;

    // 0x141d74eed: add rax, qword ptr [rbp - 0x18]
    rax = t148;

    // 0x141d74ef8: pop rbp
    rbp = v2057;

    // 0x1403b1007: mov rsp, r12
    rsp = v7364;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7190;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7276;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7132;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7458;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7434;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7512;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7715;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b1017: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t149;
    *(uint8_t*)0x7fff001fee4e = t150;
    *(uint8_t*)0x7fff001fee4d = t151;
    *(uint8_t*)0x7fff001fee4c = t152;
    *(uint8_t*)0x7fff001fee4b = t153;
    *(uint8_t*)0x7fff001fee4a = t154;
    *(uint8_t*)0x7fff001fee49 = t155;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t156;
    *(uint8_t*)0x7fff001fee76 = t157;
    *(uint8_t*)0x7fff001fee75 = t158;
    *(uint8_t*)0x7fff001fee74 = t159;
    *(uint8_t*)0x7fff001fee73 = t160;
    *(uint8_t*)0x7fff001fee72 = t161;
    *(uint8_t*)0x7fff001fee71 = t162;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t163;
    *(uint8_t*)0x7fff001fee96 = t164;
    *(uint8_t*)0x7fff001fee95 = t165;
    *(uint8_t*)0x7fff001fee94 = t166;
    *(uint8_t*)0x7fff001fee93 = t167;
    *(uint8_t*)0x7fff001fee92 = t168;
    *(uint8_t*)0x7fff001fee91 = t169;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t170;
    *(uint8_t*)0x7fff001feece = t171;
    *(uint8_t*)0x7fff001feecd = t172;
    *(uint8_t*)0x7fff001feecc = t173;
    *(uint8_t*)0x7fff001feecb = t174;
    *(uint8_t*)0x7fff001feeca = t175;
    *(uint8_t*)0x7fff001feec9 = t176;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t177;
    *(uint8_t*)0x7fff001fee26 = t178;
    *(uint8_t*)0x7fff001fee25 = t179;
    *(uint8_t*)0x7fff001fee24 = t180;
    *(uint8_t*)0x7fff001fee23 = t181;
    *(uint8_t*)0x7fff001fee22 = t182;
    *(uint8_t*)0x7fff001fee21 = t183;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t184;
    *(uint8_t*)0x7fff001fef2e = t185;
    *(uint8_t*)0x7fff001fef2d = t186;
    *(uint8_t*)0x7fff001fef2c = t187;
    *(uint8_t*)0x7fff001fef2b = t188;
    *(uint8_t*)0x7fff001fef2a = t189;
    *(uint8_t*)0x7fff001fef29 = t190;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t191;
    *(uint8_t*)0x7fff001fef3e = t192;
    *(uint8_t*)0x7fff001fef3d = t193;
    *(uint8_t*)0x7fff001fef3c = t194;
    *(uint8_t*)0x7fff001fef3b = t195;
    *(uint8_t*)0x7fff001fef3a = t196;
    *(uint8_t*)0x7fff001fef39 = t197;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t198;
    *(uint8_t*)0x7fff001fef46 = t199;
    *(uint8_t*)0x7fff001fef45 = t200;
    *(uint8_t*)0x7fff001fef44 = t201;
    *(uint8_t*)0x7fff001fef43 = t202;
    *(uint8_t*)0x7fff001fef42 = t203;
    *(uint8_t*)0x7fff001fef41 = t204;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t205;
    *(uint8_t*)0x7fff001fef66 = t206;
    *(uint8_t*)0x7fff001fef65 = t207;
    *(uint8_t*)0x7fff001fef64 = t208;
    *(uint8_t*)0x7fff001fef63 = t209;
    *(uint8_t*)0x7fff001fef62 = t210;
    *(uint8_t*)0x7fff001fef61 = t211;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t212;
    *(uint8_t*)0x7fff001fef96 = t213;
    *(uint8_t*)0x7fff001fef95 = t214;
    *(uint8_t*)0x7fff001fef94 = t215;
    *(uint8_t*)0x7fff001fef93 = t216;
    *(uint8_t*)0x7fff001fef92 = t217;
    *(uint8_t*)0x7fff001fef91 = t218;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t219;
    *(uint8_t*)0x7fff001fef9e = t220;
    *(uint8_t*)0x7fff001fef9d = t221;
    *(uint8_t*)0x7fff001fef9c = t222;
    *(uint8_t*)0x7fff001fef9b = t223;
    *(uint8_t*)0x7fff001fef9a = t224;
    *(uint8_t*)0x7fff001fef99 = t225;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t226;
    *(uint8_t*)0x7fff001fefb6 = t227;
    *(uint8_t*)0x7fff001fefb5 = t228;
    *(uint8_t*)0x7fff001fefb4 = t229;
    *(uint8_t*)0x7fff001fefb3 = t230;
    *(uint8_t*)0x7fff001fefb2 = t231;
    *(uint8_t*)0x7fff001fefb1 = t232;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14040e57c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14013f799: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14013f7aa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d73eaa: push rbp
    *(uint8_t*)0x7fff001fee37 = t205;
    *(uint8_t*)0x7fff001fee36 = t206;
    *(uint8_t*)0x7fff001fee35 = t207;
    *(uint8_t*)0x7fff001fee34 = t208;
    *(uint8_t*)0x7fff001fee33 = t209;
    *(uint8_t*)0x7fff001fee32 = t210;
    *(uint8_t*)0x7fff001fee31 = t211;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d73f37: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2931;

    // 0x141d73f6d: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2904;

    // 0x141d73f84: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3029;

    // 0x141d73fd7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d73fde: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3135;

    // 0x141d73ff6: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3152;

    // 0x141d74004: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb44256ab5ead60b;

    // 0x141d74007: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141d74017: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb44256ab5ead60c;

    // 0x141d74021: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3207;

    // 0x141d7408d: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x3d;
    *(uint8_t*)0x7fff001fed3d = 0x2e;
    *(uint8_t*)0x7fff001fed3c = 0x9f;
    *(uint8_t*)0x7fff001fed3b = 0x10;
    *(uint8_t*)0x7fff001fed3a = 0x2d;
    *(uint8_t*)0x7fff001fed39 = 0xab;
    *(uint64_t*)0x7fff001fed38 = v3333;

    // 0x141d740b6: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141d740c2: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t233;
    *(uint8_t*)0x7fff001fed46 = t234;
    *(uint8_t*)0x7fff001fed45 = t235;
    *(uint8_t*)0x7fff001fed44 = t236;
    *(uint8_t*)0x7fff001fed43 = t237;
    *(uint8_t*)0x7fff001fed42 = t238;
    *(uint8_t*)0x7fff001fed41 = t239;
    *(uint64_t*)0x7fff001fed40 = v3390;

    // 0x141d740d1: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x94;
    *(uint8_t*)0x7fff001feda6 = 0x37;
    *(uint8_t*)0x7fff001feda5 = 0xf1;
    *(uint8_t*)0x7fff001feda4 = 0xa;
    *(uint8_t*)0x7fff001feda3 = 0xcd;
    *(uint8_t*)0x7fff001feda2 = 0xda;
    *(uint8_t*)0x7fff001feda1 = 0x12;
    *(uint64_t*)0x7fff001feda0 = v3413;

    // 0x141d740dd: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t240;
    *(uint8_t*)0x7fff001fedce = t241;
    *(uint8_t*)0x7fff001fedcd = t242;
    *(uint8_t*)0x7fff001fedcc = t243;
    *(uint8_t*)0x7fff001fedcb = t244;
    *(uint8_t*)0x7fff001fedca = t245;
    *(uint8_t*)0x7fff001fedc9 = t246;
    *(uint64_t*)0x7fff001fedc8 = v3426;

    // 0x141d740e6: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v3439;

    // 0x141d740f5: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t247;
    *(uint8_t*)0x7fff001fed56 = t248;
    *(uint8_t*)0x7fff001fed55 = t249;
    *(uint8_t*)0x7fff001fed54 = t250;
    *(uint8_t*)0x7fff001fed53 = t251;
    *(uint8_t*)0x7fff001fed52 = t252;
    *(uint8_t*)0x7fff001fed51 = t253;
    *(uint64_t*)0x7fff001fed50 = v3452;

    // 0x141d7410c: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3467;

    // 0x141d7411b: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t254;
    *(uint8_t*)0x7fff001fed36 = t255;
    *(uint8_t*)0x7fff001fed35 = t256;
    *(uint8_t*)0x7fff001fed34 = t257;
    *(uint8_t*)0x7fff001fed33 = t258;
    *(uint8_t*)0x7fff001fed32 = t259;
    *(uint8_t*)0x7fff001fed31 = t260;
    *(uint64_t*)0x7fff001fed30 = v3480;

    // 0x141d7412a: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t261;
    *(uint8_t*)0x7fff001fedc6 = t262;
    *(uint8_t*)0x7fff001fedc5 = t263;
    *(uint8_t*)0x7fff001fedc4 = t264;
    *(uint8_t*)0x7fff001fedc3 = t265;
    *(uint8_t*)0x7fff001fedc2 = t266;
    *(uint8_t*)0x7fff001fedc1 = t267;
    *(uint64_t*)0x7fff001fedc0 = v3493;

    // 0x141d74136: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t268;
    *(uint8_t*)0x7fff001fed16 = t269;
    *(uint8_t*)0x7fff001fed15 = t270;
    *(uint8_t*)0x7fff001fed14 = t271;
    *(uint8_t*)0x7fff001fed13 = t272;
    *(uint8_t*)0x7fff001fed12 = t273;
    *(uint8_t*)0x7fff001fed11 = t274;
    *(uint64_t*)0x7fff001fed10 = v3506;

    // 0x141d74140: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3519;

    // 0x141d74153: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xeee7d1211186b71b;

    // 0x141d74159: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3549;

    // 0x141d7416c: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xeee7d1211186b71c;

    // 0x141d74172: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3579;

    // 0x141d74186: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3465;

    // 0x141d741dc: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x8f;
    *(uint8_t*)0x7fff001fedfe = 0x21;
    *(uint8_t*)0x7fff001fedfd = 0x1f;
    *(uint8_t*)0x7fff001fedfc = 0x9b;
    *(uint8_t*)0x7fff001fedfb = 0x5d;
    *(uint8_t*)0x7fff001fedfa = 0xf8;
    *(uint8_t*)0x7fff001fedf9 = 0xe8;
    *(uint64_t*)0x7fff001fedf8 = v3098;

    // 0x141d741e4: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3709;

    // 0x141d74287: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3646;

    // 0x141d742b3: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3865;

    // 0x141d74307: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d74314: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4064;

    // 0x141d74345: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4148;

    // 0x141d74375: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x141d743a8: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4257;

    // 0x141d743b4: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4283;

    // 0x141d743f4: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d743fc: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d74403: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141d7440c: mov dword ptr [rbp - 0x50], r8d
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x141d74452: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d74465: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d74472: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d74483: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d744d9: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d744e6: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d74503: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7450e: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d74527: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x7d;
    *(uint8_t*)0x7fff001fedd6 = 0x8;
    *(uint8_t*)0x7fff001fedd5 = 0xdd;
    *(uint8_t*)0x7fff001fedd4 = 0x5;
    *(uint8_t*)0x7fff001fedd3 = 0x46;
    *(uint8_t*)0x7fff001fedd2 = 0x89;
    *(uint8_t*)0x7fff001fedd1 = 0x63;
    *(uint64_t*)0x7fff001fedd0 = v4889;

    // 0x141d7458d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x7d;
    *(uint8_t*)0x7fff001fed66 = 0x8;
    *(uint8_t*)0x7fff001fed65 = 0xdd;
    *(uint8_t*)0x7fff001fed64 = 0x5;
    *(uint8_t*)0x7fff001fed63 = 0x46;
    *(uint8_t*)0x7fff001fed62 = 0x89;
    *(uint8_t*)0x7fff001fed61 = 0x63;
    *(uint64_t*)0x7fff001fed60 = v5002;

    // 0x141d7466e: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t275;
    *(uint8_t*)0x7fff001fedde = t276;
    *(uint8_t*)0x7fff001feddd = t277;
    *(uint8_t*)0x7fff001feddc = t278;
    *(uint8_t*)0x7fff001feddb = t279;
    *(uint8_t*)0x7fff001fedda = t280;
    *(uint8_t*)0x7fff001fedd9 = t281;
    *(uint64_t*)0x7fff001fedd8 = v5261;

    // 0x141d746c4: cmp r9, rax
    *(bytes<0>*)<sym> = t282;

    // 0x141d746f4: and r8d, esi
    *(bytes<0>*)<sym> = t283;

    // 0x141d746f7: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t284;
    *(uint8_t*)0x7fff001fee26 = t285;
    *(uint8_t*)0x7fff001fee25 = t286;
    *(uint8_t*)0x7fff001fee24 = t287;
    *(uint8_t*)0x7fff001fee23 = t288;
    *(uint8_t*)0x7fff001fee22 = t289;
    *(uint8_t*)0x7fff001fee21 = t290;
    *(uint64_t*)0x7fff001fee20 = v5425;

    // 0x141d74706: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0xae;
    *(uint8_t*)0x7fff001fede6 = 0x18;
    *(uint8_t*)0x7fff001fede5 = 0xe4;
    *(uint8_t*)0x7fff001fede4 = 0x48;
    *(uint8_t*)0x7fff001fede3 = 0xec;
    *(uint8_t*)0x7fff001fede2 = 0x4f;
    *(uint8_t*)0x7fff001fede1 = 0x94;
    *(uint64_t*)0x7fff001fede0 = v5454;

    // 0x141d74794: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x35;
    *(uint8_t*)0x7fff001fed6e = 0x2b;
    *(uint8_t*)0x7fff001fed6d = 0x2f;
    *(uint8_t*)0x7fff001fed6c = 0xa5;
    *(uint8_t*)0x7fff001fed6b = 0xf5;
    *(uint8_t*)0x7fff001fed6a = 0xf8;
    *(uint8_t*)0x7fff001fed69 = 0x6a;
    *(uint64_t*)0x7fff001fed68 = v5619;

    // 0x141d747d7: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xf1;
    *(uint8_t*)0x7fff001fed76 = 0x8e;
    *(uint8_t*)0x7fff001fed75 = 0x6e;
    *(uint8_t*)0x7fff001fed74 = 0xcd;
    *(uint8_t*)0x7fff001fed73 = 0x9f;
    *(uint8_t*)0x7fff001fed72 = 0x2e;
    *(uint8_t*)0x7fff001fed71 = 0x26;
    *(uint64_t*)0x7fff001fed70 = v5699;

    // 0x141d747e3: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5719;

    // 0x141d74848: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x48;
    *(uint8_t*)0x7fff001fed7e = 0xa8;
    *(uint8_t*)0x7fff001fed7d = 0xac;
    *(uint8_t*)0x7fff001fed7c = 0xf;
    *(uint8_t*)0x7fff001fed7b = 0xe7;
    *(uint8_t*)0x7fff001fed7a = 0xf1;
    *(uint8_t*)0x7fff001fed79 = 0x75;
    *(uint64_t*)0x7fff001fed78 = v5838;

    // 0x141d74881: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5902;

    // 0x141d74895: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t291;
    *(uint8_t*)0x7fff001fed96 = t292;
    *(uint8_t*)0x7fff001fed95 = t293;
    *(uint8_t*)0x7fff001fed94 = t294;
    *(uint8_t*)0x7fff001fed93 = t295;
    *(uint8_t*)0x7fff001fed92 = t296;
    *(uint8_t*)0x7fff001fed91 = t297;
    *(uint64_t*)0x7fff001fed90 = v5751;

    // 0x141d748fe: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x35;
    *(uint8_t*)0x7fff001fedee = 0x7a;
    *(uint8_t*)0x7fff001feded = 0x82;
    *(uint8_t*)0x7fff001fedec = 0xe7;
    *(uint8_t*)0x7fff001fedeb = 0xec;
    *(uint8_t*)0x7fff001fedea = 0x18;
    *(uint8_t*)0x7fff001fede9 = 0x7c;
    *(uint64_t*)0x7fff001fede8 = v6056;

    // 0x141d7490e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6085;

    // 0x141d74997: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6252;

    // 0x141d749ae: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb1ea8a61464fb02f;

    // 0x141d749f3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf67ed4418fa48406;

    // 0x141d74a35: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5f64d0904ed94a4f;

    // 0x141d74a47: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6465;

    // 0x141d74abe: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t298;
    *(uint8_t*)0x7fff001fee1e = t299;
    *(uint8_t*)0x7fff001fee1d = t300;
    *(uint8_t*)0x7fff001fee1c = t301;
    *(uint8_t*)0x7fff001fee1b = t302;
    *(uint8_t*)0x7fff001fee1a = t303;
    *(uint8_t*)0x7fff001fee19 = t304;
    *(uint64_t*)0x7fff001fee18 = v6639;

    // 0x141d74b03: and edi, 0x12fa416
    *(bytes<0>*)<sym> = t305;

    // 0x141d74b13: cmp rdx, rsi
    *(bytes<0>*)<sym> = t306;

    // 0x141d74b2f: mov qword ptr [rsi + rcx], r10
    *(uint8_t*)0x7fff001ff00f = 0x7d;
    *(uint8_t*)0x7fff001ff00e = 0x8;
    *(uint8_t*)0x7fff001ff00d = 0xdd;
    *(uint8_t*)0x7fff001ff00c = 0x5;
    *(uint8_t*)0x7fff001ff00b = 0x46;
    *(uint8_t*)0x7fff001ff00a = 0x89;
    *(uint8_t*)0x7fff001ff009 = 0x63;
    *(uint64_t*)0x7fff001ff008 = v6769;

    // 0x141d74b33: or r9d, edi
    *(bytes<0>*)<sym> = t307;

    // 0x141d74b36: cmp r8, 0x28d66973
    *(bytes<0>*)<sym> = t308;

    // 0x141d74b3d: mov edi, eax
    *(bytes<0>*)<sym> = t309;

    // 0x141d74b3f: adc edi, 0
    *(bytes<0>*)<sym> = t310;

    // 0x141d74b42: sub edi, r9d
    *(bytes<0>*)<sym> = t311;

    // 0x141d74b45: add edi, 0x897d20b
    *(bytes<0>*)<sym> = t312;

    // 0x141d74b70: and r11d, eax
    *(bytes<0>*)<sym> = t313;

    // 0x141d74b7b: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t314;
    *(uint8_t*)0x7fff001fee16 = t315;
    *(uint8_t*)0x7fff001fee15 = t316;
    *(uint8_t*)0x7fff001fee14 = t317;
    *(uint8_t*)0x7fff001fee13 = t318;
    *(uint8_t*)0x7fff001fee12 = t319;
    *(uint8_t*)0x7fff001fee11 = t320;
    *(uint64_t*)0x7fff001fee10 = v6892;

    // 0x141d74b98: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6928;

    // 0x141d74bc7: cmp r13, rax
    *(bytes<0>*)<sym> = t321;

    // 0x141d74bca: adc r9d, r15d
    *(bytes<0>*)<sym> = t322;

    // 0x141d74bd0: cmp r13, rsi
    *(bytes<0>*)<sym> = t323;

    // 0x141d74bd3: sbb r9d, r11d
    *(bytes<0>*)<sym> = t324;

    // 0x141d74cc0: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t325;
    *(uint8_t*)0x7fff001fee46 = t326;
    *(uint8_t*)0x7fff001fee45 = t327;
    *(uint8_t*)0x7fff001fee44 = t328;
    *(uint8_t*)0x7fff001fee43 = t329;
    *(uint8_t*)0x7fff001fee42 = t330;
    *(uint8_t*)0x7fff001fee41 = t331;
    *(uint64_t*)0x7fff001fee40 = v7318;

    // 0x141d74cc3: mov qword ptr [rax + 8], r12
    *(uint8_t*)0x7fff001fee4f = t332;
    *(uint8_t*)0x7fff001fee4e = t333;
    *(uint8_t*)0x7fff001fee4d = t334;
    *(uint8_t*)0x7fff001fee4c = t335;
    *(uint8_t*)0x7fff001fee4b = t336;
    *(uint8_t*)0x7fff001fee4a = t337;
    *(uint8_t*)0x7fff001fee49 = t338;
    *(uint64_t*)0x7fff001fee48 = v7190;

    // 0x141d74cc7: mov qword ptr [rax + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t339;
    *(uint8_t*)0x7fff001fee96 = t340;
    *(uint8_t*)0x7fff001fee95 = t341;
    *(uint8_t*)0x7fff001fee94 = t342;
    *(uint8_t*)0x7fff001fee93 = t343;
    *(uint8_t*)0x7fff001fee92 = t344;
    *(uint8_t*)0x7fff001fee91 = t345;
    *(uint64_t*)0x7fff001fee90 = v7276;

    // 0x141d74ccb: mov qword ptr [rax + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t346;
    *(uint8_t*)0x7fff001feece = t347;
    *(uint8_t*)0x7fff001feecd = t348;
    *(uint8_t*)0x7fff001feecc = t349;
    *(uint8_t*)0x7fff001feecb = t350;
    *(uint8_t*)0x7fff001feeca = t351;
    *(uint8_t*)0x7fff001feec9 = t352;
    *(uint64_t*)0x7fff001feec8 = v7132;

    // 0x141d74d20: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x7d;
    *(uint8_t*)0x7fff001fef36 = 0x8;
    *(uint8_t*)0x7fff001fef35 = 0xdd;
    *(uint8_t*)0x7fff001fef34 = 0x5;
    *(uint8_t*)0x7fff001fef33 = 0x46;
    *(uint8_t*)0x7fff001fef32 = 0x89;
    *(uint8_t*)0x7fff001fef31 = 0x63;
    *(uint64_t*)0x7fff001fef30 = v7458;

    // 0x141d74d28: mov qword ptr [r12 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t353;
    *(uint8_t*)0x7fff001fef46 = t354;
    *(uint8_t*)0x7fff001fef45 = t355;
    *(uint8_t*)0x7fff001fef44 = t356;
    *(uint8_t*)0x7fff001fef43 = t357;
    *(uint8_t*)0x7fff001fef42 = t358;
    *(uint8_t*)0x7fff001fef41 = t359;
    *(uint64_t*)0x7fff001fef40 = v7434;

    // 0x141d74d81: cmp rdi, r14
    *(bytes<0>*)<sym> = v7525;

    // 0x141d74d88: mov qword ptr [r12 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t360;
    *(uint8_t*)0x7fff001fef9e = t361;
    *(uint8_t*)0x7fff001fef9d = t362;
    *(uint8_t*)0x7fff001fef9c = t363;
    *(uint8_t*)0x7fff001fef9b = t364;
    *(uint8_t*)0x7fff001fef9a = t365;
    *(uint8_t*)0x7fff001fef99 = t366;
    *(uint64_t*)0x7fff001fef98 = v7512;

    // 0x141d74d90: cmp r9, r14
    *(bytes<0>*)<sym> = v7558;

    // 0x141d74ded: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t367;
    *(uint8_t*)0x7fff001fefb6 = t368;
    *(uint8_t*)0x7fff001fefb5 = t369;
    *(uint8_t*)0x7fff001fefb4 = t370;
    *(uint8_t*)0x7fff001fefb3 = t371;
    *(uint8_t*)0x7fff001fefb2 = t372;
    *(uint8_t*)0x7fff001fefb1 = t373;
    *(uint64_t*)0x7fff001fefb0 = v7715;

    // 0x141d74e4d: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t374;
    *(uint8_t*)0x7fff001fefde = t375;
    *(uint8_t*)0x7fff001fefdd = t376;
    *(uint8_t*)0x7fff001fefdc = t377;
    *(uint8_t*)0x7fff001fefdb = t378;
    *(uint8_t*)0x7fff001fefda = t379;
    *(uint8_t*)0x7fff001fefd9 = t380;
    *(uint64_t*)0x7fff001fefd8 = v7822;

    // 0x1403b100a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x10;
    *(uint64_t*)0x7fff001fee38 = 0x1403b100f;

    // 0x1403b1017: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x10;
    *(uint64_t*)0x7fff001feff8 = 0x1403b101b;

    // 0x7d08dd0546897a60: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = 0x18;
```
