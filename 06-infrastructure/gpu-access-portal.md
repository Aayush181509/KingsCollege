# GPU Access Portal — Scheduling and Sharing GPUs Across the College

*Status: proposed design for review, 2026-12-17. The need for a portal is decided (D-010). The design, quotas and timetable below are proposals [ASSUMPTION] (A-016) until approved and tested. Software facts checked 2026-12 [VERIFIED: R-022].*

## 1. What the portal does

One web address where any student, faculty member or department signs in with a college Google account and uses AI computing from anywhere, without touching the machine. One scheduler decides who gets the GPU and when, using published rules.

**Design principle: one scheduler owns every GPU.** Notebooks, training jobs and class bookings all go through the same queue. If people can also log in to the machine directly, quotas stop working.

## 2. Who gets access to what

| Level | Who | What they get | How they get it |
|---|---|---|---|
| **1. Open** | Every student and staff member | Campus AI assistant; browser notebooks without a GPU | Automatic with college login |
| **2. Class** | Students in a timetabled course | GPU notebooks during the class slot | Faculty books the slot for the course |
| **3. Project** | Approved student projects and capstones | GPU notebooks and queued jobs, with a monthly quota | Short request form, approved by the supervisor |
| **4. Research** | MSAI theses and faculty research | Longer jobs and a larger quota | Supervisor or AI Center lead approves |

Most people only ever need Level 1. That keeps the GPU free for work that needs it.

## 3. How a request flows

1. **Sign in** through the browser with the college Google account. Login is restricted to the college domain.
2. **Choose** a notebook, a job to run, or a class booking.
3. **The scheduler checks** the person's level, remaining quota and the timetable.
4. **The work runs** on a free GPU in its own workspace, or waits in the queue with its position shown.
5. **Automatic stop:** idle notebooks close and jobs end at their time limit, so the GPU is released.
6. **Every use is logged** by program, course and project.

**When the queue is too long,** the lab administrator can move urgent work to the prepaid cloud GPU account ([cloud-gpu-options.md](cloud-gpu-options.md)).

## 4. Fair allocation (proposed starting shares)

Capacity: one GPU gives about 6,100 usable hours a year ([onprem-gpu-options.md](onprem-gpu-options.md) §6.2, planning estimate), or about 508 hours a month.

| Group | Share | Hours a month (about) | Maximum length per job |
|---|---|---|---|
| MSAI theses and coursework (20 students) | 30% | 152 | 12 hours; longer with approval |
| Booked classes, all programs | 25% | 127 | The class slot |
| Technology projects and capstones | 25% | 127 | 8 hours |
| MBA Data Analytics and Applied AI (60 students) | 10% | 51 | 4 hours |
| Faculty research and college services | 10% | 51 | 12 hours |

- **Shares are priorities, not walls.** Unused time goes to whoever is waiting. A group that has used more than its share moves down the queue. This is Slurm's standard fair-share method.
- **Per-person limits** stop one user from filling the queue: one GPU job running at a time for students.
- **Review every term** against the usage logs.

## 5. Daily timetable (proposed)

With one 24 GB GPU, a campus AI model and a large training job do not fit comfortably together. The day is therefore divided:

| Time | Mode | What runs |
|---|---|---|
| Daytime (class hours) | **Class and campus AI** | A small campus AI model, booked classes and light notebooks |
| Evening | **Projects** | Project notebooks and short jobs from the queue |
| Night and weekends | **Long jobs** | Fine-tuning and thesis training; weekly maintenance |

Exact hours follow the college timetable. Class bookings are recurring reservations in the scheduler.

## 6. How it is built

| Part | Software | Runs on | Job |
|---|---|---|---|
| Portal and notebooks | JupyterHub, with college Google login | King's CPU server | The web page people use |
| Link to the scheduler | batchspawner | King's CPU server | Starts each notebook as a scheduled job |
| Scheduler | Slurm | CPU server (control), GPU machine (work) | Queue, quotas, bookings, fair share, usage records |
| Campus AI model | vLLM or Ollama | GPU machine | One shared model for many users |
| Chat page | Open WebUI | King's CPU server | Simple chat for non-technical users |
| Monitoring | NVIDIA DCGM Exporter and Prometheus, with a dashboard | CPU server | GPU use, queue and temperature |

All of it is open-source or free to self-host, so there is no licence cost. The real cost is setup and upkeep by the initiative lead and student interns.

**Why not the simpler all-in-one version?** The Littlest JupyterHub is easier to install and suits a single machine. It is a good fallback if Slurm proves too much to maintain, but on its own it has no shared job queue across several GPUs.

## 7. Access from anywhere

- People need only a browser, on campus or at home. Nothing is installed on their laptops.
- The GPU machine is never exposed to the internet. Only the portal page is reachable.
- Two ways to publish the portal:
  - **King's own web server and domain,** if the college has a public address.
  - **Cloudflare Tunnel,** which makes outbound-only connections and needs no public IP address. Traffic then passes through a third party, so check this against the privacy rules first.
- Administrators connect through a VPN, not through the portal.

## 8. Rules and safety

- Accounts follow the college Google account and close when a student leaves.
- Each user has a storage limit and a private folder. Student work is backed up nightly.
- Personal or sensitive data is allowed only on the campus model, with approval, and within the AI-use policy (`05-governance`).
- No crypto-mining, commercial work or account sharing. Misuse pauses access.
- The usage log is visible to the AI Center. Monthly totals by program, without names, go to leadership.

## 9. Limits to be honest about

- **Sharing one GPU is not full isolation.** Slurm can split a GPU into shares, but by default it does not stop one job from using another's memory. Start with one heavy job at a time, and share only for light class notebooks. True isolation (MIG) comes with the Phase 2 and 3 cards.
- **A class of 30 cannot each have a GPU.** Classes share the campus model, take turns on the queue, or use free Kaggle and Colab.
- **The RTX 4090 needs its owners' agreement.** Slurm runs on Linux. If the video-editing machine runs Windows, it must be restarted into Linux for portal hours, so the dedicated machine comes first.
- **The system depends on a few people.** Written procedures and two trained interns are needed before launch.

## 10. Rollout

| Stage | When | What | Ready when |
|---|---|---|---|
| 0 | Month 1, before hardware arrives | Portal, Google login and CPU notebooks on King's server | 10 test users can sign in from home |
| 1 | Month 2 | GPU machine, scheduler, quotas and bookings | Two test projects run without manual help |
| 2 | Month 3 | Campus AI model, chat page and usage dashboard; pilot in 2–3 courses | Load test with 10, 20, 40 and 70 simulated users |
| 3 | After the pilot | RTX 4090 in agreed hours; cloud overflow; Phase 2 hardware if triggers are met | Term review of shares and quotas |

## 11. What we measure

GPU hours used by program, average waiting time, share of bookings used, number of active users, and failed or stopped jobs. These decide whether the upgrade triggers in [compute-recommendation.md](compute-recommendation.md) §5 are met.

## 12. Needed before building

1. King's CPU server: specifications, operating system and spare capacity.
2. Whether the college has a public IP address, and who manages the domain.
3. Google Workspace administrator approval for the portal login.
4. The RTX 4090 machine: operating system and agreed off-hours.
5. Two interns and a named system owner.
