# Devirtualized pseudocode — chain driver_1403f3d68

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f3d68` |
| seed | `0x83fed7fa74a5687b` |
| insns_emulated | `4000` |
| expected_insns | `787` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25e66` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 786 |
| raw mem_writes | 7304 |
| stmts after lifting | 8090 |
| constant-only writes before fold | 7413 |
| constant-only writes after fold  | 7413 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 6771 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25e68
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v2933 + v2057)
    t3 = (v2957 - v2940)
    t4 = (v2982 + v2972)
    t5 = (v3002 - v2940)
    t6 = (v3004 - v2998)
    t7 = (v3020 + v3012)
    t8 = (v2998 + v2940)
    t9 = (v4266 ^ v4264)
   t10 = (v4268 * v4264)
   t11 = (v4279 >> 0x3c)
   t12 = (v4288 >> 0x20)
   t13 = (v4290 >> (zext<64>(extract<7:0>(v4281)) & 0x3f))
   t14 = (v4297 ^ v4275)
   t15 = (v4312 * v4264)
   t16 = (v4325 ^ v4323)
   t17 = (v4327 * v4323)
   t18 = (v4338 >> 0x3c)
   t19 = (v4347 >> 0x20)
   t20 = (v4349 >> (zext<64>(extract<7:0>(v4340)) & 0x3f))
   t21 = (v4356 ^ v4334)
   t22 = (v4363 * v4323)
   t23 = (v4370 ^ v4319)
   t24 = (v4381 ^ v4374)
   t25 = (v4392 ^ v4390)
   t26 = (v4394 * v4390)
   t27 = (v4405 >> 0x3c)
   t28 = (v4414 >> 0x20)
   t29 = (v4416 >> (zext<64>(extract<7:0>(v4407)) & 0x3f))
   t30 = (v4423 ^ v4401)
   t31 = (v4430 * v4390)
   t32 = (v4437 ^ v4319)
   t33 = (v4450 ^ v4448)
   t34 = (v4463 * v4448)
   t35 = (v4474 >> 0x3c)
   t36 = (v4483 >> 0x20)
   t37 = (v4485 >> (zext<64>(extract<7:0>(v4476)) & 0x3f))
   t38 = (v4499 ^ v4441)
   t39 = (v4501 | v4383)
   t40 = (v4492 ^ v4470)
   t41 = (v4515 * v4448)
   t42 = (v4522 ^ v4319)
   t43 = (v4533 ^ v4526)
   t44 = (v4535 | v4508)
   t45 = concat(0x0, ((v4601 == 1) ? 0x1 : 0x0))
   t46 = (v4607 ^ v4605)
   t47 = (v4609 * v4605)
   t48 = (v4620 >> 0x3c)
   t49 = (v4629 >> 0x20)
   t50 = (v4631 >> (zext<64>(extract<7:0>(v4622)) & 0x3f))
   t51 = (v4638 ^ v4616)
   t52 = (v4645 * v4605)
   t53 = (v4652 ^ v4319)
   t54 = (v4674 - v4304)
   t55 = (v4705 + v4697)
   t56 = (v4775 ^ v4771)
   t57 = (v4777 * v4771)
   t58 = (v4788 >> 0x3c)
   t59 = (v4797 >> 0x20)
   t60 = (v4799 >> (zext<64>(extract<7:0>(v4790)) & 0x3f))
   t61 = (v4806 ^ v4784)
   t62 = (v4822 ^ v4820)
   t63 = (v4824 * v4820)
   t64 = (v4835 >> 0x3c)
   t65 = (v4844 >> 0x20)
   t66 = (v4846 >> (zext<64>(extract<7:0>(v4837)) & 0x3f))
   t67 = (v4813 * v4771)
   t68 = (v4853 ^ v4831)
   t69 = (v4864 * v4820)
   t70 = (v4860 ^ v4871)
   t71 = concat(0x0, ((v4950 == 1) ? 0x1 : 0x0))
   t72 = (v4963 ^ v4961)
   t73 = (v4965 * v4961)
   t74 = (v4976 >> 0x3c)
   t75 = (v4985 >> 0x20)
   t76 = (v4987 >> (zext<64>(extract<7:0>(v4978)) & 0x3f))
   t77 = (v4994 ^ v4972)
   t78 = (v5001 * v4961)
   t79 = zext<?>(v5012)
   t80 = (v5008 ^ v4871)
   t81 = concat(0x0, ((v5044 == 1) ? 0x1 : 0x0))
   t82 = (v5057 ^ v5055)
   t83 = (v5059 * v5055)
   t84 = (v5070 >> 0x3c)
   t85 = (v5079 >> 0x20)
   t86 = (v5081 >> (zext<64>(extract<7:0>(v5072)) & 0x3f))
   t87 = (v5088 ^ v5066)
   t88 = (v5112 * v5055)
   t89 = (v5119 ^ v4871)
   t90 = concat(0x0, ((v5145 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v5149)
   t92 = (v4773 ^ v5159)
   t93 = (v5161 * v5159)
   t94 = (v5172 >> 0x3c)
   t95 = (v5181 >> 0x20)
   t96 = (v5183 >> (zext<64>(extract<7:0>(v5174)) & 0x3f))
   t97 = zext<?>(v5197)
   t98 = zext<?>(v5200)
   t99 = (v5190 ^ v5168)
  t100 = (v5217 * v5159)
  t101 = (v5224 ^ v4871)
  t102 = (v5235 - v4304)
  t103 = (v5269 + v5261)
  t104 = (v5382 + v3619)
  t105 = (v5402 - v5398)
  t106 = (v5499 - v5501)
  t107 = concat(extract<63:8>(v5410), 0x0)
  t108 = (v5601 - v5599)
  t109 = zext<?>(v6051)
  t110 = zext<?>(v6061)
  t111 = zext<?>(v6064)
  t112 = (v6095 + v5228)
  t113 = zext<?>(v6119)
  t114 = zext<?>(v6130)
  t115 = (v6141 + v4656)
  t116 = zext<?>(v6168)
  t117 = zext<?>(v6181)
  t118 = (v6103 >> 0x20)
  t119 = zext<?>(v6197)
  t120 = zext<?>(v6369)
  t121 = (v6149 >> 0x20)
  t122 = (v6866 * v6864)
  t123 = (v6872 >> 0x20)
  t124 = (v6881 >> 0x3c)
  t125 = (v6874 >> (zext<64>(extract<7:0>(v6883)) & 0x3f))
  t126 = (v6890 ^ v6868)
  t127 = (v6899 * v6864)
  t128 = (v6906 ^ v6860)
  t129 = (v6931 * v6910)
  t130 = -(v6933)
  t131 = (v6949 * v6910)
  t132 = (v6955 ^ v6860)
  t133 = (v6957 ^ v6951)
  t134 = (v6971 * v6910)
  t135 = (v6977 - v6973)
  t136 = extract<63:56>(v2048)
  t137 = extract<55:48>(v2048)
  t138 = extract<47:40>(v2048)
  t139 = extract<39:32>(v2048)
  t140 = extract<31:24>(v2048)
  t141 = extract<23:16>(v2048)
  t142 = extract<15:8>(v2048)
  t143 = extract<63:56>(v2050)
  t144 = extract<55:48>(v2050)
  t145 = extract<47:40>(v2050)
  t146 = extract<39:32>(v2050)
  t147 = extract<31:24>(v2050)
  t148 = extract<23:16>(v2050)
  t149 = extract<15:8>(v2050)
  t150 = extract<63:56>(v2054)
  t151 = extract<55:48>(v2054)
  t152 = extract<47:40>(v2054)
  t153 = extract<39:32>(v2054)
  t154 = extract<31:24>(v2054)
  t155 = extract<23:16>(v2054)
  t156 = extract<15:8>(v2054)
  t157 = extract<63:56>(v2058)
  t158 = extract<55:48>(v2058)
  t159 = extract<47:40>(v2058)
  t160 = extract<39:32>(v2058)
  t161 = extract<31:24>(v2058)
  t162 = extract<23:16>(v2058)
  t163 = extract<15:8>(v2058)
  t164 = extract<63:56>(v2056)
  t165 = extract<55:48>(v2056)
  t166 = extract<47:40>(v2056)
  t167 = extract<39:32>(v2056)
  t168 = extract<31:24>(v2056)
  t169 = extract<23:16>(v2056)
  t170 = extract<15:8>(v2056)
  t171 = extract<63:56>(v2051)
  t172 = extract<55:48>(v2051)
  t173 = extract<47:40>(v2051)
  t174 = extract<39:32>(v2051)
  t175 = extract<31:24>(v2051)
  t176 = extract<23:16>(v2051)
  t177 = extract<15:8>(v2051)
  t178 = extract<63:56>(v2053)
  t179 = extract<55:48>(v2053)
  t180 = extract<47:40>(v2053)
  t181 = extract<39:32>(v2053)
  t182 = extract<31:24>(v2053)
  t183 = extract<23:16>(v2053)
  t184 = extract<15:8>(v2053)
  t185 = extract<63:56>(v2055)
  t186 = extract<55:48>(v2055)
  t187 = extract<47:40>(v2055)
  t188 = extract<39:32>(v2055)
  t189 = extract<31:24>(v2055)
  t190 = extract<23:16>(v2055)
  t191 = extract<15:8>(v2055)
  t192 = extract<63:56>(v2057)
  t193 = extract<55:48>(v2057)
  t194 = extract<47:40>(v2057)
  t195 = extract<39:32>(v2057)
  t196 = extract<31:24>(v2057)
  t197 = extract<23:16>(v2057)
  t198 = extract<15:8>(v2057)
  t199 = extract<63:56>(v2403)
  t200 = extract<55:48>(v2403)
  t201 = extract<47:40>(v2403)
  t202 = extract<39:32>(v2403)
  t203 = extract<31:24>(v2403)
  t204 = extract<23:16>(v2403)
  t205 = extract<15:8>(v2403)
  t206 = extract<63:56>(v2059)
  t207 = extract<55:48>(v2059)
  t208 = extract<47:40>(v2059)
  t209 = extract<39:32>(v2059)
  t210 = extract<31:24>(v2059)
  t211 = extract<23:16>(v2059)
  t212 = extract<15:8>(v2059)
  t213 = extract<63:56>(v2049)
  t214 = extract<55:48>(v2049)
  t215 = extract<47:40>(v2049)
  t216 = extract<39:32>(v2049)
  t217 = extract<31:24>(v2049)
  t218 = extract<23:16>(v2049)
  t219 = extract<15:8>(v2049)
  t220 = extract<63:56>(v3619)
  t221 = extract<55:48>(v3619)
  t222 = extract<47:40>(v3619)
  t223 = extract<39:32>(v3619)
  t224 = extract<31:24>(v3619)
  t225 = extract<23:16>(v3619)
  t226 = extract<15:8>(v3619)
  t227 = extract<63:56>(v3632)
  t228 = extract<55:48>(v3632)
  t229 = extract<47:40>(v3632)
  t230 = extract<39:32>(v3632)
  t231 = extract<31:24>(v3632)
  t232 = extract<23:16>(v3632)
  t233 = extract<15:8>(v3632)
  t234 = extract<63:56>(v3647)
  t235 = extract<55:48>(v3647)
  t236 = extract<47:40>(v3647)
  t237 = extract<39:32>(v3647)
  t238 = extract<31:24>(v3647)
  t239 = extract<23:16>(v3647)
  t240 = extract<15:8>(v3647)
  t241 = extract<63:56>(v3660)
  t242 = extract<55:48>(v3660)
  t243 = extract<47:40>(v3660)
  t244 = extract<39:32>(v3660)
  t245 = extract<31:24>(v3660)
  t246 = extract<23:16>(v3660)
  t247 = extract<15:8>(v3660)
  t248 = extract<63:56>(v3673)
  t249 = extract<55:48>(v3673)
  t250 = extract<47:40>(v3673)
  t251 = extract<39:32>(v3673)
  t252 = extract<31:24>(v3673)
  t253 = extract<23:16>(v3673)
  t254 = extract<15:8>(v3673)
  t255 = extract<63:56>(v3686)
  t256 = extract<55:48>(v3686)
  t257 = extract<47:40>(v3686)
  t258 = extract<39:32>(v3686)
  t259 = extract<31:24>(v3686)
  t260 = extract<23:16>(v3686)
  t261 = extract<15:8>(v3686)
  t262 = extract<63:56>(v3699)
  t263 = extract<55:48>(v3699)
  t264 = extract<47:40>(v3699)
  t265 = extract<39:32>(v3699)
  t266 = extract<31:24>(v3699)
  t267 = extract<23:16>(v3699)
  t268 = extract<15:8>(v3699)
  t269 = extract<63:56>(v3645)
  t270 = extract<55:48>(v3645)
  t271 = extract<47:40>(v3645)
  t272 = extract<39:32>(v3645)
  t273 = extract<31:24>(v3645)
  t274 = extract<23:16>(v3645)
  t275 = extract<15:8>(v3645)
  t276 = extract<63:56>(v4656)
  t277 = extract<55:48>(v4656)
  t278 = extract<47:40>(v4656)
  t279 = extract<39:32>(v4656)
  t280 = extract<31:24>(v4656)
  t281 = extract<23:16>(v4656)
  t282 = extract<15:8>(v4656)
  t283 = (v4928 - v4935)
  t284 = ((v4950 == 1) ? 0x1 : 0x0)
  t285 = extract<31:0>(v4952)
  t286 = (v5022 - v5029)
  t287 = ((v5044 == 1) ? 0x1 : 0x0)
  t288 = extract<31:0>(v5046)
  t289 = (v5123 - v5130)
  t290 = extract<31:0>(v5147)
  t291 = ((v5145 == 1) ? 0x1 : 0x0)
  t292 = (v5197 & v5149)
  t293 = extract<63:56>(v5580)
  t294 = extract<55:48>(v5580)
  t295 = extract<47:40>(v5580)
  t296 = extract<39:32>(v5580)
  t297 = extract<31:24>(v5580)
  t298 = extract<23:16>(v5580)
  t299 = extract<15:8>(v5580)
  t300 = extract<63:56>(v5615)
  t301 = extract<55:48>(v5615)
  t302 = extract<47:40>(v5615)
  t303 = extract<39:32>(v5615)
  t304 = extract<31:24>(v5615)
  t305 = extract<23:16>(v5615)
  t306 = extract<15:8>(v5615)
  t307 = (v6061 & extract<31:0>(v4952))
  t308 = extract<31:0>(v6103)
  t309 = (v6119 + 0xbc5b9036)
  t310 = (0x1 - extract<31:0>(v6149))
  t311 = extract<31:0>(v6149)
  t312 = (extract<31:0>(v6190) - v6181)
  t313 = (extract<31:0>(v6367) - 0xde92e5a5)
  t314 = extract<31:24>(v6149)
  t315 = extract<23:16>(v6149)
  t316 = extract<15:8>(v6149)
  t317 = extract<31:24>(v6472)
  t318 = extract<23:16>(v6472)
  t319 = extract<15:8>(v6472)
  t320 = extract<7:0>(v6472)
  t321 = extract<31:0>(v6472)
  t322 = extract<63:56>(v6738)
  t323 = extract<55:48>(v6738)
  t324 = extract<47:40>(v6738)
  t325 = extract<39:32>(v6738)
  t326 = extract<31:24>(v6738)
  t327 = extract<23:16>(v6738)
  t328 = extract<15:8>(v6738)
  t329 = extract<63:56>(v6746)
  t330 = extract<55:48>(v6746)
  t331 = extract<47:40>(v6746)
  t332 = extract<39:32>(v6746)
  t333 = extract<31:24>(v6746)
  t334 = extract<23:16>(v6746)
  t335 = extract<15:8>(v6746)
  t336 = extract<63:56>(v6778)
  t337 = extract<55:48>(v6778)
  t338 = extract<47:40>(v6778)
  t339 = extract<39:32>(v6778)
  t340 = extract<31:24>(v6778)
  t341 = extract<23:16>(v6778)
  t342 = extract<15:8>(v6778)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424fece7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412ee225: mov rbp, rsp
    rbp = v2783;

    // 0x1412ee22f: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1412ee237: mov r11, r12
    r11 = v2673;

    // 0x1412ee23a: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v2744;

    // 0x1412ee259: mov rcx, rax
    rcx = v2828;

    // 0x1412ee27e: mov r9, rdx
    r9 = v2867;

    // 0x1412ee281: mov rcx, qword ptr [r11 + 0xa8]
    rcx = v2315;

    // 0x1412ee2a7: setb bl
    rbx = t1;

    // 0x1412ee2ad: or bl, r9b
    rbx = t1;

    // 0x1412ee2b0: mov r13, r9
    r13 = v2869;

    // 0x1412ee2ba: add rsi, rdi
    rsi = v2820;

    // 0x1412ee2ca: add rdi, qword ptr [r11 + 0x120]
    rdi = t2;

    // 0x1412ee2de: mov r9, r10
    r9 = v2805;

    // 0x1412ee2e1: mov rbx, r10
    rbx = v2805;

    // 0x1412ee2e8: sub r9, rdi
    r9 = t3;

    // 0x1412ee2f8: add r10, r9
    r10 = t4;

    // 0x1412ee2fb: imul r10, rdx
    r10 = v2990;

    // 0x1412ee2ff: mov r8, rax
    r8 = v2828;

    // 0x1412ee302: sub r8, rdi
    r8 = t5;

    // 0x1412ee305: sub r8, r10
    r8 = t6;

    // 0x1412ee312: add r9, r8
    r9 = t7;

    // 0x1412ee319: add r10, rdi
    r10 = t8;

    // 0x1412ee31c: add r10, r9
    r10 = v3034;

    // 0x1412ee349: imul r8, rdx
    r8 = v3078;

    // 0x1412ee363: mov r9, qword ptr [r11 + 0xf0]
    r9 = v2406;

    // 0x1412ee374: add r14, rdi
    r14 = v3138;

    // 0x1412ee3a5: imul rdi, rdx
    rdi = v3193;

    // 0x1412ee3ca: mov rax, r9
    rax = v3124;

    // 0x1412ee3cd: xor r9, r15
    r9 = v3242;

    // 0x1412ee3d4: mov rcx, r9
    rcx = v3253;

    // 0x1412ee3db: mov rdi, r9
    rdi = v3253;

    // 0x1412ee3ef: mov r14, rax
    r14 = v3244;

    // 0x1412ee3f2: xor r14, rbx
    r14 = v3282;

    // 0x1412ee3f9: mov rcx, r14
    rcx = v3293;

    // 0x1412ee400: mov r8, r14
    r8 = v3293;

    // 0x1412ee432: mov r9, rax
    r9 = v3244;

    // 0x1412ee435: xor r9, rdi
    r9 = v3361;

    // 0x1412ee43c: mov rcx, r9
    rcx = v3372;

    // 0x1412ee443: mov rbx, r9
    rbx = v3372;

    // 0x1412ee46e: mov rbx, rax
    rbx = v3244;

    // 0x1412ee478: xor rbx, r9
    rbx = v3428;

    // 0x1412ee47f: mov rcx, rbx
    rcx = v3450;

    // 0x1412ee486: mov r14, rbx
    r14 = v3450;

    // 0x1412ee48d: shr r14, cl
    r14 = v3465;

    // 0x1412ee4b9: xor rax, rdi
    rax = v3522;

    // 0x1412ee4c0: mov rcx, rax
    rcx = v3531;

    // 0x1412ee4c7: mov r14, rax
    r14 = v3531;

    // 0x1412ee4ee: mov rax, qword ptr [r11]
    rax = v2710;

    // 0x1412ee4f5: mov rcx, qword ptr [r11 + 8]
    rcx = v2048;

    // 0x1412ee4fd: mov rax, qword ptr [r11 + 0x30]
    rax = v2050;

    // 0x1412ee508: mov r14, qword ptr [r11 + 0x50]
    r14 = v2054;

    // 0x1412ee50c: mov rax, qword ptr [r11 + 0xe8]
    rax = v2051;

    // 0x1412ee51a: mov rax, qword ptr [r11 + 0xf8]
    rax = v2053;

    // 0x1412ee528: mov rax, qword ptr [r11 + 0x150]
    rax = v2403;

    // 0x1412ee536: mov rax, qword ptr [r11 + 0x158]
    rax = v2059;

    // 0x1412ee544: mov rax, qword ptr [r11 + 0x170]
    rax = v2049;

    // 0x1412ee595: mov r9, rdi
    r9 = v3757;

    // 0x1412ee5a2: mov r8, rax
    r8 = v3755;

    // 0x1412ee5a5: xor r8, rdi
    r8 = v3761;

    // 0x1412ee5ac: mov rcx, r8
    rcx = v3772;

    // 0x1412ee5b3: mov rsi, r8
    rsi = v3772;

    // 0x1412ee5c0: mov r11, r9
    r11 = v3801;

    // 0x1412ee5db: mov r9, rax
    r9 = v3755;

    // 0x1412ee5de: xor r9, r8
    r9 = v3832;

    // 0x1412ee5e5: mov rcx, r9
    rcx = v3843;

    // 0x1412ee5ec: mov rdi, r9
    rdi = v3843;

    // 0x1412ee60a: mov r9, rax
    r9 = v3755;

    // 0x1412ee60d: xor r9, r8
    r9 = v3890;

    // 0x1412ee614: mov rcx, r9
    rcx = v3901;

    // 0x1412ee61b: mov r10, r9
    r10 = v3901;

    // 0x1412ee632: mov rdi, rcx
    rdi = v3932;

    // 0x1412ee66d: sub r8, r15
    r8 = v4003;

    // 0x1412ee677: imul r8, rcx
    r8 = v4005;

    // 0x1412ee67b: mov rcx, rdi
    rcx = v3939;

    // 0x1412ee68e: mov r9, rax
    r9 = v3755;

    // 0x1412ee698: xor r9, rdi
    r9 = v4041;

    // 0x1412ee69f: mov rcx, r9
    rcx = v4063;

    // 0x1412ee6a6: mov r10, r9
    r10 = v4063;

    // 0x1412ee6dd: mov r9, rdx
    r9 = v4143;

    // 0x1412ee6ee: mov rdi, rax
    rdi = v3755;

    // 0x1412ee6f1: xor rdi, rdx
    rdi = v4163;

    // 0x1412ee6f8: mov rcx, rdi
    rcx = v4174;

    // 0x1412ee6ff: mov rax, rdi
    rax = v4174;

    // 0x1412ee71a: add r8, r15
    r8 = v4026;

    // 0x1412ee731: mov r10, rcx
    r10 = v4258;

    // 0x1412ee73e: mov rsi, r14
    rsi = v3645;

    // 0x1412ee741: xor rsi, rdx
    rsi = t9;

    // 0x1412ee744: imul rsi, rdx
    rsi = t10;

    // 0x1412ee748: mov rcx, rsi
    rcx = v4275;

    // 0x1412ee74b: shr rcx, 0x3c
    rcx = t11;

    // 0x1412ee74f: mov rax, rsi
    rax = v4275;

    // 0x1412ee752: shr rax, 0x20
    rax = t12;

    // 0x1412ee756: shr rax, cl
    rax = t13;

    // 0x1412ee759: add r10, r8
    r10 = v4232;

    // 0x1412ee75c: xor rax, rsi
    rax = t14;

    // 0x1412ee75f: imul rax, rdx
    rax = t15;

    // 0x1412ee76d: mov rsi, r14
    rsi = v3645;

    // 0x1412ee770: xor rsi, rdx
    rsi = t16;

    // 0x1412ee773: imul rsi, rdx
    rsi = t17;

    // 0x1412ee777: mov rcx, rsi
    rcx = v4334;

    // 0x1412ee77a: shr rcx, 0x3c
    rcx = t18;

    // 0x1412ee77e: mov rdi, rsi
    rdi = v4334;

    // 0x1412ee781: shr rdi, 0x20
    rdi = t19;

    // 0x1412ee785: shr rdi, cl
    rdi = t20;

    // 0x1412ee788: xor rdi, rsi
    rdi = t21;

    // 0x1412ee78b: imul rdi, rdx
    rdi = t22;

    // 0x1412ee78f: xor rdi, rax
    rdi = t23;

    // 0x1412ee79c: xor rdx, rdi
    rdx = t24;

    // 0x1412ee7a9: mov r8, r14
    r8 = v3645;

    // 0x1412ee7ac: xor r8, rdi
    r8 = t25;

    // 0x1412ee7af: imul r8, rdi
    r8 = t26;

    // 0x1412ee7b3: mov rcx, r8
    rcx = v4401;

    // 0x1412ee7b6: shr rcx, 0x3c
    rcx = t27;

    // 0x1412ee7ba: mov rsi, r8
    rsi = v4401;

    // 0x1412ee7bd: shr rsi, 0x20
    rsi = t28;

    // 0x1412ee7c1: shr rsi, cl
    rsi = t29;

    // 0x1412ee7c4: xor rsi, r8
    rsi = t30;

    // 0x1412ee7c7: imul rsi, rdi
    rsi = t31;

    // 0x1412ee7cb: xor rsi, rax
    rsi = t32;

    // 0x1412ee7d8: mov r8, r14
    r8 = v3645;

    // 0x1412ee7e2: xor r8, rdi
    r8 = t33;

    // 0x1412ee7e5: imul r8, rdi
    r8 = t34;

    // 0x1412ee7e9: mov rcx, r8
    rcx = v4470;

    // 0x1412ee7ec: shr rcx, 0x3c
    rcx = t35;

    // 0x1412ee7f0: mov r9, r8
    r9 = v4470;

    // 0x1412ee7f3: shr r9, 0x20
    r9 = t36;

    // 0x1412ee7f7: shr r9, cl
    r9 = t37;

    // 0x1412ee804: xor rcx, rsi
    rcx = t38;

    // 0x1412ee807: or rcx, rdx
    rcx = t39;

    // 0x1412ee80a: xor r9, r8
    r9 = t40;

    // 0x1412ee80d: imul r9, rdi
    r9 = t41;

    // 0x1412ee811: xor r9, rax
    r9 = t42;

    // 0x1412ee81e: xor rdx, r9
    rdx = t43;

    // 0x1412ee845: or rdx, rcx
    rdx = t44;

    // 0x1412ee848: sete dil
    rdi = t45;

    // 0x1412ee856: mov rsi, r14
    rsi = v3645;

    // 0x1412ee859: xor rsi, rdx
    rsi = t46;

    // 0x1412ee85c: imul rsi, rdx
    rsi = t47;

    // 0x1412ee860: mov rcx, rsi
    rcx = v4616;

    // 0x1412ee863: shr rcx, 0x3c
    rcx = t48;

    // 0x1412ee867: mov r8, rsi
    r8 = v4616;

    // 0x1412ee86a: shr r8, 0x20
    r8 = t49;

    // 0x1412ee86e: shr r8, cl
    r8 = t50;

    // 0x1412ee871: xor r8, rsi
    r8 = t51;

    // 0x1412ee874: imul r8, rdx
    r8 = t52;

    // 0x1412ee878: xor r8, rax
    r8 = t53;

    // 0x1412ee882: mov rax, r8
    rax = v4656;

    // 0x1412ee885: sub rax, r10
    rax = t54;

    // 0x1412ee888: mov r15, r10
    r15 = v4304;

    // 0x1412ee88f: sub rax, r11
    rax = v4676;

    // 0x1412ee89c: add r10, rax
    r10 = t55;

    // 0x1412ee8b9: mov r9, r12
    r9 = v2809;

    // 0x1412ee8d3: mov r12, qword ptr [rbp - 0x98]
    r12 = v3686;

    // 0x1412ee8da: mov rax, r12
    rax = v4773;

    // 0x1412ee8dd: xor rax, r8
    rax = t56;

    // 0x1412ee8e0: imul rax, r8
    rax = t57;

    // 0x1412ee8e4: mov rcx, rax
    rcx = v4784;

    // 0x1412ee8e7: shr rcx, 0x3c
    rcx = t58;

    // 0x1412ee8eb: mov rdi, rax
    rdi = v4784;

    // 0x1412ee8ee: shr rdi, 0x20
    rdi = t59;

    // 0x1412ee8f2: shr rdi, cl
    rdi = t60;

    // 0x1412ee8f5: xor rdi, rax
    rdi = t61;

    // 0x1412ee902: mov rbx, r12
    rbx = v4773;

    // 0x1412ee905: xor rbx, rsi
    rbx = t62;

    // 0x1412ee908: imul rbx, rsi
    rbx = t63;

    // 0x1412ee90c: mov rcx, rbx
    rcx = v4831;

    // 0x1412ee90f: shr rcx, 0x3c
    rcx = t64;

    // 0x1412ee913: mov rdx, rbx
    rdx = v4831;

    // 0x1412ee916: shr rdx, 0x20
    rdx = t65;

    // 0x1412ee91a: shr rdx, cl
    rdx = t66;

    // 0x1412ee91d: imul rdi, r8
    rdi = t67;

    // 0x1412ee921: xor rdx, rbx
    rdx = t68;

    // 0x1412ee924: imul rdx, rsi
    rdx = t69;

    // 0x1412ee936: add rsi, r15
    rsi = v4684;

    // 0x1412ee951: xor rdi, rdx
    rdi = t70;

    // 0x1412ee963: sete al
    rax = t71;

    // 0x1412ee973: mov r13, r12
    r13 = v4773;

    // 0x1412ee976: xor r13, rdi
    r13 = t72;

    // 0x1412ee979: imul r13, rdi
    r13 = t73;

    // 0x1412ee97d: mov rcx, r13
    rcx = v4972;

    // 0x1412ee980: shr rcx, 0x3c
    rcx = t74;

    // 0x1412ee984: mov rbx, r13
    rbx = v4972;

    // 0x1412ee987: shr rbx, 0x20
    rbx = t75;

    // 0x1412ee98b: shr rbx, cl
    rbx = t76;

    // 0x1412ee98e: xor rbx, r13
    rbx = t77;

    // 0x1412ee991: imul rbx, rdi
    rbx = t78;

    // 0x1412ee995: mov edi, eax
    rdi = t79;

    // 0x1412ee99a: xor rbx, rdx
    rbx = t80;

    // 0x1412ee9ad: sete r9b
    r9 = t81;

    // 0x1412ee9bf: mov rax, r12
    rax = v4773;

    // 0x1412ee9c2: xor rax, rbx
    rax = t82;

    // 0x1412ee9c5: imul rax, rbx
    rax = t83;

    // 0x1412ee9c9: mov rcx, rax
    rcx = v5066;

    // 0x1412ee9cc: shr rcx, 0x3c
    rcx = t84;

    // 0x1412ee9d0: mov r13, rax
    r13 = v5066;

    // 0x1412ee9d3: shr r13, 0x20
    r13 = t85;

    // 0x1412ee9d7: shr r13, cl
    r13 = t86;

    // 0x1412ee9e4: mov r14, qword ptr [rbp - 0x18]
    r14 = v3146;

    // 0x1412ee9e8: mov r15, qword ptr [rbp - 0x10]
    r15 = v3223;

    // 0x1412ee9f0: xor r13, rax
    r13 = t87;

    // 0x1412ee9f3: imul r13, rbx
    r13 = t88;

    // 0x1412ee9f7: xor r13, rdx
    r13 = t89;

    // 0x1412eea09: sete cl
    rcx = t90;

    // 0x1412eea0c: mov r14d, ecx
    r14 = t91;

    // 0x1412eea1c: xor r12, rax
    r12 = t92;

    // 0x1412eea1f: imul r12, rax
    r12 = t93;

    // 0x1412eea23: mov rcx, r12
    rcx = v5168;

    // 0x1412eea26: shr rcx, 0x3c
    rcx = t94;

    // 0x1412eea2a: mov r15, r12
    r15 = v5168;

    // 0x1412eea2d: shr r15, 0x20
    r15 = t95;

    // 0x1412eea31: shr r15, cl
    r15 = t96;

    // 0x1412eea34: mov ecx, r9d
    rcx = t97;

    // 0x1412eea37: and ecx, r14d
    rcx = t98;

    // 0x1412eea3c: mov rdi, rcx
    rdi = v5208;

    // 0x1412eea3f: xor r15, r12
    r15 = t99;

    // 0x1412eea42: imul r15, rax
    r15 = t100;

    // 0x1412eea46: xor r15, rdx
    r15 = t101;

    // 0x1412eea49: mov rax, r15
    rax = v5228;

    // 0x1412eea4c: sub rax, qword ptr [rbp - 0x80]
    rax = t102;

    // 0x1412eea50: sub rax, r11
    rax = v5237;

    // 0x1412eea53: sub rax, r10
    rax = v5245;

    // 0x1412eea56: sub rax, r8
    rax = v5253;

    // 0x1412eea63: add rcx, rax
    rcx = t103;

    // 0x1412eea6a: add rsi, r8
    rsi = v5279;

    // 0x1412eea7a: mov rsi, rdi
    rsi = v5215;

    // 0x1412eea85: add r11, rcx
    r11 = v5297;

    // 0x1412eea96: mov r12, qword ptr [rbp - 0x88]
    r12 = v2809;

    // 0x1412eeaa9: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3740;

    // 0x1412eeab0: mov rdi, r14
    rdi = v5369;

    // 0x1412eeac3: add rdi, r9
    rdi = v5382;

    // 0x1412eeac6: imul rdi, qword ptr [rbp - 0x68]
    rdi = v5390;

    // 0x1412eeacb: add r9, qword ptr [rbp - 0x78]
    r9 = t104;

    // 0x1412eeacf: sub r9, rdi
    r9 = t105;

    // 0x1412eead2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4715;

    // 0x1412eead6: or rdx, qword ptr [rbp - 0x58]
    rdx = v4572;

    // 0x1412eeada: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4911;

    // 0x1412eeade: or rbx, rsi
    rbx = v5305;

    // 0x1412eeae1: mov rsi, rdx
    rsi = v5420;

    // 0x1412eeae4: or rsi, rbx
    rsi = v5429;

    // 0x1412eeae7: mov r13, qword ptr [rbp - 0x38]
    r13 = v4143;

    // 0x1412eeaeb: mov r10, r13
    r10 = v5445;

    // 0x1412eeaee: or r10, rsi
    r10 = v5438;

    // 0x1412eeb05: add rax, r10
    rax = v5456;

    // 0x1412eeb08: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4119;

    // 0x1412eeb1c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3632;

    // 0x1412eeb23: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3660;

    // 0x1412eeb2a: sub rcx, r10
    rcx = t106;

    // 0x1412eeb2d: mov r9b, byte ptr [rbp - 1]
    r9 = t107;

    // 0x1412eeb3b: mov r8, qword ptr [rbp - 0x50]
    r8 = v2807;

    // 0x1412eeb52: or rsi, rax
    rsi = v5567;

    // 0x1412eeb59: add rcx, r10
    rcx = v5501;

    // 0x1412eeb60: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3645;

    // 0x1412eeb67: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3712;

    // 0x1412eeb6e: sub rdi, rcx
    rdi = t108;

    // 0x1412eeb75: add rdi, rcx
    rdi = v5599;

    // 0x1412eeba3: or rdi, r14
    rdi = v5677;

    // 0x1412eeba6: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3647;

    // 0x1412eebad: sub rcx, rdi
    rcx = v5691;

    // 0x1412eebb4: add rcx, rdi
    rcx = v5684;

    // 0x1412eebcb: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3244;

    // 0x1412eebd2: mov rsi, rcx
    rsi = v5733;

    // 0x1412eebe5: or rax, rdx
    rax = v5420;

    // 0x1412eebf9: mov r10, rsi
    r10 = v5768;

    // 0x1412eebff: sub r10, r9
    r10 = v5777;

    // 0x1412eec0f: add r9, rdi
    r9 = v5726;

    // 0x1412eec23: add rdi, r11
    rdi = v5813;

    // 0x1412eec2d: mov rdi, rcx
    rdi = v5733;

    // 0x1412eec30: mov r9, qword ptr [rbp - 0x100]
    r9 = v3673;

    // 0x1412eec37: sub r9, rcx
    r9 = v5846;

    // 0x1412eec3e: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3725;

    // 0x1412eec45: sub rcx, rdi
    rcx = v5860;

    // 0x1412eec48: sub rcx, r9
    rcx = v5862;

    // 0x1412eec4f: add rcx, r9
    rcx = v5856;

    // 0x1412eec52: add rcx, rdi
    rcx = v5844;

    // 0x1412eec5c: mov rax, qword ptr [rbp - 0x110]
    rax = v3699;

    // 0x1412eec63: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3755;

    // 0x1412eec6a: sub rax, rcx
    rax = v5909;

    // 0x1412eec6d: or rdx, r13
    rdx = v5445;

    // 0x1412eec74: sub rsi, rcx
    rsi = v5768;

    // 0x1412eec7b: sub rsi, rdx
    rsi = v5932;

    // 0x1412eec8f: add rdx, rax
    rdx = v5940;

    // 0x1412eec99: mov rax, qword ptr [rbp - 0x70]
    rax = v2805;

    // 0x1412eec9d: mov r13, qword ptr [rbp - 0x60]
    r13 = v3606;

    // 0x1412eecbe: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2915;

    // 0x1412eeccd: mov edi, dword ptr [rbp - 0x24]
    rdi = t109;

    // 0x1412eecd2: mov ebx, dword ptr [rbp - 0x28]
    rbx = t110;

    // 0x1412eecd5: and ebx, dword ptr [rbp - 0x30]
    rbx = t111;

    // 0x1412eed00: add r10, r15
    r10 = t112;

    // 0x1412eed11: mov edi, r10d
    rdi = t113;

    // 0x1412eed14: sub edi, r8d
    rdi = t113;

    // 0x1412eed17: add edi, r11d
    rdi = t114;

    // 0x1412eed27: add r15, qword ptr [rbp - 0xb8]
    r15 = t115;

    // 0x1412eed35: sub r9d, r15d
    r9 = t116;

    // 0x1412eed3c: add r9d, r15d
    r9 = t117;

    // 0x1412eed3f: shr r10, 0x20
    r10 = t118;

    // 0x1412eed43: sub r10d, r9d
    r10 = t119;

    // 0x1412eed50: mov rax, qword ptr [rbp - 0x20]
    rax = v6024;

    // 0x1412eed62: mov r13, qword ptr [rbp - 0x40]
    r13 = v4715;

    // 0x1412eed8b: mov r11, qword ptr [rbp - 0x50]
    r11 = v2807;

    // 0x1412eedb0: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3619;

    // 0x1412eedb4: sub esi, edx
    rsi = t120;

    // 0x1412eedb8: sub esi, ecx
    rsi = t120;

    // 0x1412eedef: add r10d, r9d
    r10 = t117;

    // 0x1412eedf9: shr r15, 0x20
    r15 = t121;

    // 0x1412eee04: mov r12, r11
    r12 = v6310;

    // 0x1412eee11: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3801;

    // 0x1412eee34: add rcx, rdx
    rcx = v6502;

    // 0x1412eee37: imul rcx, qword ptr [rbp - 0x68]
    rcx = v6504;

    // 0x1412eee51: sub rdx, rsi
    rdx = v6516;

    // 0x1412eee66: sub rdx, rdi
    rdx = v6538;

    // 0x1412eee7a: sub rdx, r9
    rdx = v6560;

    // 0x1412eee8f: sub rdx, r10
    rdx = v6582;

    // 0x1412eeea4: add rax, qword ptr [rbp - 0x70]
    rax = v2805;

    // 0x1412eeeab: add rax, rsi
    rax = v6634;

    // 0x1412eeeae: add rax, rdi
    rax = v6642;

    // 0x1412eeeb1: add rax, r9
    rax = v6650;

    // 0x1412eeeb4: add rax, r10
    rax = v6658;

    // 0x1412eeeb7: add rax, r11
    rax = v6666;

    // 0x1412eeed2: pop rbp
    rbp = v2057;

    // 0x1404492a6: mov rsp, r12
    rsp = v6486;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5478;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5580;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5615;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5705;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5825;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v5890;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5964;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v6732;

    // 0x14014ff7b: mov rax, rcx
    rax = v6726;

    // 0x14014ff88: mov r10, rsi
    r10 = v6860;

    // 0x14014ff8b: imul r10, r8
    r10 = t122;

    // 0x14014ff8f: mov rbx, r10
    rbx = v6868;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t123;

    // 0x14014ff96: mov rcx, r10
    rcx = v6868;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t124;

    // 0x14014ff9d: shr rbx, cl
    rbx = t125;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v6782;

    // 0x14014ffa3: xor rbx, r10
    rbx = t126;

    // 0x14014ffa6: imul rbx, r8
    rbx = t127;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t128;

    // 0x14014ffb1: or rax, r9
    rax = v6756;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t129;

    // 0x14014ffc9: neg rcx
    rcx = t130;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t131;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t132;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t133;

    // 0x14014fff8: imul rdx, rbx
    rdx = t134;

    // 0x140150003: sub r9, rdx
    r9 = t135;

    // 0x140150006: mov rdx, rax
    rdx = v6924;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t136;
    *(uint8_t*)0x7fff001fee4e = t137;
    *(uint8_t*)0x7fff001fee4d = t138;
    *(uint8_t*)0x7fff001fee4c = t139;
    *(uint8_t*)0x7fff001fee4b = t140;
    *(uint8_t*)0x7fff001fee4a = t141;
    *(uint8_t*)0x7fff001fee49 = t142;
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
    *(uint8_t*)0x7fff001fee77 = t143;
    *(uint8_t*)0x7fff001fee76 = t144;
    *(uint8_t*)0x7fff001fee75 = t145;
    *(uint8_t*)0x7fff001fee74 = t146;
    *(uint8_t*)0x7fff001fee73 = t147;
    *(uint8_t*)0x7fff001fee72 = t148;
    *(uint8_t*)0x7fff001fee71 = t149;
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
    *(uint8_t*)0x7fff001fee97 = t150;
    *(uint8_t*)0x7fff001fee96 = t151;
    *(uint8_t*)0x7fff001fee95 = t152;
    *(uint8_t*)0x7fff001fee94 = t153;
    *(uint8_t*)0x7fff001fee93 = t154;
    *(uint8_t*)0x7fff001fee92 = t155;
    *(uint8_t*)0x7fff001fee91 = t156;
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
    *(uint8_t*)0x7fff001feecf = t157;
    *(uint8_t*)0x7fff001feece = t158;
    *(uint8_t*)0x7fff001feecd = t159;
    *(uint8_t*)0x7fff001feecc = t160;
    *(uint8_t*)0x7fff001feecb = t161;
    *(uint8_t*)0x7fff001feeca = t162;
    *(uint8_t*)0x7fff001feec9 = t163;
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
    *(uint8_t*)0x7fff001fee27 = t164;
    *(uint8_t*)0x7fff001fee26 = t165;
    *(uint8_t*)0x7fff001fee25 = t166;
    *(uint8_t*)0x7fff001fee24 = t167;
    *(uint8_t*)0x7fff001fee23 = t168;
    *(uint8_t*)0x7fff001fee22 = t169;
    *(uint8_t*)0x7fff001fee21 = t170;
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
    *(uint8_t*)0x7fff001fef2f = t171;
    *(uint8_t*)0x7fff001fef2e = t172;
    *(uint8_t*)0x7fff001fef2d = t173;
    *(uint8_t*)0x7fff001fef2c = t174;
    *(uint8_t*)0x7fff001fef2b = t175;
    *(uint8_t*)0x7fff001fef2a = t176;
    *(uint8_t*)0x7fff001fef29 = t177;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t178;
    *(uint8_t*)0x7fff001fef3e = t179;
    *(uint8_t*)0x7fff001fef3d = t180;
    *(uint8_t*)0x7fff001fef3c = t181;
    *(uint8_t*)0x7fff001fef3b = t182;
    *(uint8_t*)0x7fff001fef3a = t183;
    *(uint8_t*)0x7fff001fef39 = t184;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t185;
    *(uint8_t*)0x7fff001fef46 = t186;
    *(uint8_t*)0x7fff001fef45 = t187;
    *(uint8_t*)0x7fff001fef44 = t188;
    *(uint8_t*)0x7fff001fef43 = t189;
    *(uint8_t*)0x7fff001fef42 = t190;
    *(uint8_t*)0x7fff001fef41 = t191;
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
    *(uint8_t*)0x7fff001fef67 = t192;
    *(uint8_t*)0x7fff001fef66 = t193;
    *(uint8_t*)0x7fff001fef65 = t194;
    *(uint8_t*)0x7fff001fef64 = t195;
    *(uint8_t*)0x7fff001fef63 = t196;
    *(uint8_t*)0x7fff001fef62 = t197;
    *(uint8_t*)0x7fff001fef61 = t198;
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
    *(uint8_t*)0x7fff001fef97 = t199;
    *(uint8_t*)0x7fff001fef96 = t200;
    *(uint8_t*)0x7fff001fef95 = t201;
    *(uint8_t*)0x7fff001fef94 = t202;
    *(uint8_t*)0x7fff001fef93 = t203;
    *(uint8_t*)0x7fff001fef92 = t204;
    *(uint8_t*)0x7fff001fef91 = t205;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t206;
    *(uint8_t*)0x7fff001fef9e = t207;
    *(uint8_t*)0x7fff001fef9d = t208;
    *(uint8_t*)0x7fff001fef9c = t209;
    *(uint8_t*)0x7fff001fef9b = t210;
    *(uint8_t*)0x7fff001fef9a = t211;
    *(uint8_t*)0x7fff001fef99 = t212;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t213;
    *(uint8_t*)0x7fff001fefb6 = t214;
    *(uint8_t*)0x7fff001fefb5 = t215;
    *(uint8_t*)0x7fff001fefb4 = t216;
    *(uint8_t*)0x7fff001fefb3 = t217;
    *(uint8_t*)0x7fff001fefb2 = t218;
    *(uint8_t*)0x7fff001fefb1 = t219;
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

    // 0x1403f3d7f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424fecf8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424fed06: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1424fed1b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1412ee224: push rbp
    *(uint8_t*)0x7fff001fee37 = t192;
    *(uint8_t*)0x7fff001fee36 = t193;
    *(uint8_t*)0x7fff001fee35 = t194;
    *(uint8_t*)0x7fff001fee34 = t195;
    *(uint8_t*)0x7fff001fee33 = t196;
    *(uint8_t*)0x7fff001fee32 = t197;
    *(uint8_t*)0x7fff001fee31 = t198;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412ee278: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd2565f4d72ed0804;

    // 0x1412ee294: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x1f6e6b9202db55c;

    // 0x1412ee2a4: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x1f6e6b9202db55b;

    // 0x1412ee2aa: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1412ee2e4: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x1412ee377: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3146;

    // 0x1412ee3bc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3223;

    // 0x1412ee471: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3244;

    // 0x1412ee4e7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9077e245297f6cab;

    // 0x1412ee4ea: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x1412ee4f1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xa;
    *(uint8_t*)0x7fff001fedd6 = 0x69;
    *(uint8_t*)0x7fff001fedd5 = 0x37;
    *(uint8_t*)0x7fff001fedd4 = 0x62;
    *(uint8_t*)0x7fff001fedd3 = 0x15;
    *(uint8_t*)0x7fff001fedd2 = 0x93;
    *(uint8_t*)0x7fff001fedd1 = 0x7d;
    *(uint64_t*)0x7fff001fedd0 = v3606;

    // 0x1412ee4f9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t220;
    *(uint8_t*)0x7fff001fedbe = t221;
    *(uint8_t*)0x7fff001fedbd = t222;
    *(uint8_t*)0x7fff001fedbc = t223;
    *(uint8_t*)0x7fff001fedbb = t224;
    *(uint8_t*)0x7fff001fedba = t225;
    *(uint8_t*)0x7fff001fedb9 = t226;
    *(uint64_t*)0x7fff001fedb8 = v3619;

    // 0x1412ee501: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t227;
    *(uint8_t*)0x7fff001fed56 = t228;
    *(uint8_t*)0x7fff001fed55 = t229;
    *(uint8_t*)0x7fff001fed54 = t230;
    *(uint8_t*)0x7fff001fed53 = t231;
    *(uint8_t*)0x7fff001fed52 = t232;
    *(uint8_t*)0x7fff001fed51 = t233;
    *(uint64_t*)0x7fff001fed50 = v3632;

    // 0x1412ee513: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t234;
    *(uint8_t*)0x7fff001fed46 = t235;
    *(uint8_t*)0x7fff001fed45 = t236;
    *(uint8_t*)0x7fff001fed44 = t237;
    *(uint8_t*)0x7fff001fed43 = t238;
    *(uint8_t*)0x7fff001fed42 = t239;
    *(uint8_t*)0x7fff001fed41 = t240;
    *(uint64_t*)0x7fff001fed40 = v3647;

    // 0x1412ee521: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t241;
    *(uint8_t*)0x7fff001fed5e = t242;
    *(uint8_t*)0x7fff001fed5d = t243;
    *(uint8_t*)0x7fff001fed5c = t244;
    *(uint8_t*)0x7fff001fed5b = t245;
    *(uint8_t*)0x7fff001fed5a = t246;
    *(uint8_t*)0x7fff001fed59 = t247;
    *(uint64_t*)0x7fff001fed58 = v3660;

    // 0x1412ee52f: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t248;
    *(uint8_t*)0x7fff001fed36 = t249;
    *(uint8_t*)0x7fff001fed35 = t250;
    *(uint8_t*)0x7fff001fed34 = t251;
    *(uint8_t*)0x7fff001fed33 = t252;
    *(uint8_t*)0x7fff001fed32 = t253;
    *(uint8_t*)0x7fff001fed31 = t254;
    *(uint64_t*)0x7fff001fed30 = v3673;

    // 0x1412ee53d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t255;
    *(uint8_t*)0x7fff001fed9e = t256;
    *(uint8_t*)0x7fff001fed9d = t257;
    *(uint8_t*)0x7fff001fed9c = t258;
    *(uint8_t*)0x7fff001fed9b = t259;
    *(uint8_t*)0x7fff001fed9a = t260;
    *(uint8_t*)0x7fff001fed99 = t261;
    *(uint64_t*)0x7fff001fed98 = v3686;

    // 0x1412ee54b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t262;
    *(uint8_t*)0x7fff001fed26 = t263;
    *(uint8_t*)0x7fff001fed25 = t264;
    *(uint8_t*)0x7fff001fed24 = t265;
    *(uint8_t*)0x7fff001fed23 = t266;
    *(uint8_t*)0x7fff001fed22 = t267;
    *(uint8_t*)0x7fff001fed21 = t268;
    *(uint64_t*)0x7fff001fed20 = v3699;

    // 0x1412ee559: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0xac;
    *(uint8_t*)0x7fff001fed4a = 0x53;
    *(uint8_t*)0x7fff001fed49 = 0x7e;
    *(uint64_t*)0x7fff001fed48 = v3712;

    // 0x1412ee567: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0xa6;
    *(uint8_t*)0x7fff001fed2a = 0xbb;
    *(uint8_t*)0x7fff001fed29 = 0x99;
    *(uint64_t*)0x7fff001fed28 = v3725;

    // 0x1412ee57c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3740;

    // 0x1412ee5c3: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3801;

    // 0x1412ee635: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xf5;
    *(uint8_t*)0x7fff001fed86 = 0x93;
    *(uint8_t*)0x7fff001fed85 = 0xf2;
    *(uint8_t*)0x7fff001fed84 = 0xce;
    *(uint8_t*)0x7fff001fed83 = 0x6d;
    *(uint8_t*)0x7fff001fed82 = 0xcb;
    *(uint8_t*)0x7fff001fed81 = 0x86;
    *(uint64_t*)0x7fff001fed80 = v3932;

    // 0x1412ee653: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xf;
    *(uint8_t*)0x7fff001fed8e = 0xc3;
    *(uint8_t*)0x7fff001fed8d = 0xa7;
    *(uint8_t*)0x7fff001fed8c = 0xee;
    *(uint8_t*)0x7fff001fed8b = 0xdb;
    *(uint8_t*)0x7fff001fed8a = 0xc9;
    *(uint8_t*)0x7fff001fed89 = 0xc7;
    *(uint64_t*)0x7fff001fed88 = v3972;

    // 0x1412ee673: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4013;

    // 0x1412ee691: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3755;

    // 0x1412ee6c9: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x5a;
    *(uint8_t*)0x7fff001fed96 = 0x6d;
    *(uint8_t*)0x7fff001fed95 = 0x48;
    *(uint8_t*)0x7fff001fed94 = 0x8d;
    *(uint8_t*)0x7fff001fed93 = 0xc9;
    *(uint8_t*)0x7fff001fed92 = 0x8f;
    *(uint8_t*)0x7fff001fed91 = 0x9a;
    *(uint64_t*)0x7fff001fed90 = v4119;

    // 0x1412ee6e0: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4143;

    // 0x1412ee713: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x50;
    *(uint8_t*)0x7fff001fed66 = 0x4d;
    *(uint8_t*)0x7fff001fed65 = 0x71;
    *(uint8_t*)0x7fff001fed64 = 0x90;
    *(uint8_t*)0x7fff001fed63 = 0x32;
    *(uint8_t*)0x7fff001fed62 = 0x7;
    *(uint8_t*)0x7fff001fed61 = 0x95;
    *(uint64_t*)0x7fff001fed60 = v4214;

    // 0x1412ee7db: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t269;
    *(uint8_t*)0x7fff001feda6 = t270;
    *(uint8_t*)0x7fff001feda5 = t271;
    *(uint8_t*)0x7fff001feda4 = t272;
    *(uint8_t*)0x7fff001feda3 = t273;
    *(uint8_t*)0x7fff001feda2 = t274;
    *(uint8_t*)0x7fff001feda1 = t275;
    *(uint64_t*)0x7fff001feda0 = v3645;

    // 0x1412ee824: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2915;

    // 0x1412ee83b: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4572;

    // 0x1412ee87b: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t276;
    *(uint8_t*)0x7fff001fed7e = t277;
    *(uint8_t*)0x7fff001fed7d = t278;
    *(uint8_t*)0x7fff001fed7c = t279;
    *(uint8_t*)0x7fff001fed7b = t280;
    *(uint8_t*)0x7fff001fed7a = t281;
    *(uint8_t*)0x7fff001fed79 = t282;
    *(uint64_t*)0x7fff001fed78 = v4656;

    // 0x1412ee88b: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xce;
    *(uint8_t*)0x7fff001fedb6 = 0x80;
    *(uint8_t*)0x7fff001fedb5 = 0xa4;
    *(uint8_t*)0x7fff001fedb4 = 0xf5;
    *(uint8_t*)0x7fff001fedb3 = 0x94;
    *(uint8_t*)0x7fff001fedb2 = 0x5c;
    *(uint8_t*)0x7fff001fedb1 = 0x65;
    *(uint64_t*)0x7fff001fedb0 = v4304;

    // 0x1412ee8a2: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4715;

    // 0x1412ee8b6: cmp r12, rax
    *(bytes<0>*)<sym> = 0x45eba7759f60fb9a;

    // 0x1412ee8bc: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x41;
    *(uint8_t*)0x7fff001fedae = 0x4b;
    *(uint8_t*)0x7fff001fedad = 0x1d;
    *(uint8_t*)0x7fff001fedac = 0xb1;
    *(uint8_t*)0x7fff001fedab = 0x15;
    *(uint8_t*)0x7fff001fedaa = 0xc0;
    *(uint8_t*)0x7fff001feda9 = 0x7c;
    *(uint64_t*)0x7fff001feda8 = v2809;

    // 0x1412ee92e: mov dword ptr [rbp - 0x2c], r14d
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x1412ee949: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4911;

    // 0x1412ee960: cmp rdi, rcx
    *(bytes<0>*)<sym> = t283;

    // 0x1412ee966: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = t284;
    *(uint32_t*)0x7fff001fee00 = t285;

    // 0x1412ee995: mov edi, eax
    *(bytes<0>*)<sym> = t285;

    // 0x1412ee9aa: cmp rbx, rcx
    *(bytes<0>*)<sym> = t286;

    // 0x1412ee9b1: mov dword ptr [rbp - 0x24], r9d
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = t287;
    *(uint32_t*)0x7fff001fee0c = t288;

    // 0x1412ee9ec: mov qword ptr [rcx + r14], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5099;

    // 0x1412eea06: cmp r13, rax
    *(bytes<0>*)<sym> = t289;

    // 0x1412eea0c: mov r14d, ecx
    *(bytes<0>*)<sym> = t290;

    // 0x1412eea0f: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee08 = t291;
    *(uint32_t*)0x7fff001fee08 = t290;

    // 0x1412eea34: mov ecx, r9d
    *(bytes<0>*)<sym> = t288;

    // 0x1412eea37: and ecx, r14d
    *(bytes<0>*)<sym> = t292;

    // 0x1412eea7d: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5215;

    // 0x1412eea88: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x61;
    *(uint8_t*)0x7fff001fee26 = 0x59;
    *(uint8_t*)0x7fff001fee25 = 0x8f;
    *(uint8_t*)0x7fff001fee24 = 0x40;
    *(uint8_t*)0x7fff001fee23 = 0x96;
    *(uint8_t*)0x7fff001fee22 = 0x9a;
    *(uint8_t*)0x7fff001fee21 = 0xa0;
    *(uint64_t*)0x7fff001fee20 = v5322;

    // 0x1412eeb3f: mov qword ptr [r8], r11
    *(uint8_t*)0x7fff001fee47 = 0x61;
    *(uint8_t*)0x7fff001fee46 = 0x59;
    *(uint8_t*)0x7fff001fee45 = 0x8f;
    *(uint8_t*)0x7fff001fee44 = 0x40;
    *(uint8_t*)0x7fff001fee43 = 0x96;
    *(uint8_t*)0x7fff001fee42 = 0x9a;
    *(uint8_t*)0x7fff001fee41 = 0xa0;
    *(uint64_t*)0x7fff001fee40 = v5322;

    // 0x1412eeb42: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5478;

    // 0x1412eeb5c: mov qword ptr [r8 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t293;
    *(uint8_t*)0x7fff001fee76 = t294;
    *(uint8_t*)0x7fff001fee75 = t295;
    *(uint8_t*)0x7fff001fee74 = t296;
    *(uint8_t*)0x7fff001fee73 = t297;
    *(uint8_t*)0x7fff001fee72 = t298;
    *(uint8_t*)0x7fff001fee71 = t299;
    *(uint64_t*)0x7fff001fee70 = v5580;

    // 0x1412eeb78: mov qword ptr [r8 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t300;
    *(uint8_t*)0x7fff001fee96 = t301;
    *(uint8_t*)0x7fff001fee95 = t302;
    *(uint8_t*)0x7fff001fee94 = t303;
    *(uint8_t*)0x7fff001fee93 = t304;
    *(uint8_t*)0x7fff001fee92 = t305;
    *(uint8_t*)0x7fff001fee91 = t306;
    *(uint64_t*)0x7fff001fee90 = v5615;

    // 0x1412eebb7: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v5705;

    // 0x1412eec26: mov qword ptr [r8 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v5825;

    // 0x1412eec55: mov qword ptr [r8 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v5890;

    // 0x1412eec92: mov qword ptr [r8 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5964;

    // 0x1412eecc4: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6024;

    // 0x1412eeccd: mov edi, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t288;

    // 0x1412eecd2: mov ebx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t290;

    // 0x1412eecd5: and ebx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t307;

    // 0x1412eed11: mov edi, r10d
    *(bytes<0>*)<sym> = t308;

    // 0x1412eed17: add edi, r11d
    *(bytes<0>*)<sym> = t309;

    // 0x1412eed35: sub r9d, r15d
    *(bytes<0>*)<sym> = t310;

    // 0x1412eed3c: add r9d, r15d
    *(bytes<0>*)<sym> = t311;

    // 0x1412eed43: sub r10d, r9d
    *(bytes<0>*)<sym> = t312;

    // 0x1412eed8f: mov dword ptr [r11 + 0x198], r14d
    *(uint32_t*)0x7fff001fefd8 = 0x898f94fc;

    // 0x1412eedb4: sub esi, edx
    *(bytes<0>*)<sym> = t313;

    // 0x1412eedbf: mov dword ptr [r11 + 0x19c], esi
    *(uint32_t*)0x7fff001fefdc = 0xde92e5a5;

    // 0x1412eedd8: mov dword ptr [r11 + 0x1a0], r12d
    *(uint32_t*)0x7fff001fefe0 = 0x9d2750a2;

    // 0x1412eede8: mov dword ptr [r11 + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0x43a46fca;

    // 0x1412eedf2: mov dword ptr [r11 + 0x1a8], r10d
    *(uint8_t*)0x7fff001fefeb = t314;
    *(uint8_t*)0x7fff001fefea = t315;
    *(uint8_t*)0x7fff001fefe9 = t316;
    *(uint32_t*)0x7fff001fefe8 = v6181;

    // 0x1412eedfd: mov dword ptr [r11 + 0x1ac], r15d
    *(uint8_t*)0x7fff001fefef = t317;
    *(uint8_t*)0x7fff001fefee = t318;
    *(uint8_t*)0x7fff001fefed = t319;
    *(uint8_t*)0x7fff001fefec = t320;
    *(uint32_t*)0x7fff001fefec = t321;

    // 0x1404492a9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x92;
    *(uint64_t*)0x7fff001fee38 = 0x1404492ae;

    // 0x1404492b6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x92;
    *(uint64_t*)0x7fff001feff8 = 0x1404492ba;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t322;
    *(uint8_t*)0x7fff001feff6 = t323;
    *(uint8_t*)0x7fff001feff5 = t324;
    *(uint8_t*)0x7fff001feff4 = t325;
    *(uint8_t*)0x7fff001feff3 = t326;
    *(uint8_t*)0x7fff001feff2 = t327;
    *(uint8_t*)0x7fff001feff1 = t328;
    *(uint64_t*)0x7fff001feff0 = v6738;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t329;
    *(uint8_t*)0x7fff001fefee = t330;
    *(uint8_t*)0x7fff001fefed = t331;
    *(uint8_t*)0x7fff001fefec = t332;
    *(uint8_t*)0x7fff001fefeb = t333;
    *(uint8_t*)0x7fff001fefea = t334;
    *(uint8_t*)0x7fff001fefe9 = t335;
    *(uint64_t*)0x7fff001fefe8 = v6746;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t336;
    *(uint8_t*)0x7fff001fefe6 = t337;
    *(uint8_t*)0x7fff001fefe5 = t338;
    *(uint8_t*)0x7fff001fefe4 = t339;
    *(uint8_t*)0x7fff001fefe3 = t340;
    *(uint8_t*)0x7fff001fefe2 = t341;
    *(uint8_t*)0x7fff001fefe1 = t342;
    *(uint64_t*)0x7fff001fefe0 = v6778;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v6776;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25e66: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
