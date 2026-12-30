# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-AGTDECK.webp

Name: fm1-AGTDECK
Version: 0.6.3
Release: 1%{?dist}
Summary: A control surface for coding agents, not an instrument: the keys and screen show which of your Claude Code, Codex or other command-line agents are working, finished or waiting on you, and the buttons approve, deny, interrupt and prompt them. It needs its daemon on the computer.
License: GPL-3.0
URL: https://github.com/kevinelliott/fm-1-agent-deck
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/agtdeck-0.6.3.fwsc

%description
A control surface for coding agents, not an instrument: the keys and screen show which of your Claude Code, Codex or other command-line agents are working, finished or waiting on you, and the buttons approve, deny, interrupt and prompt them. It needs its daemon on the computer.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6.3-1
- update to Wed Dec 30 2026-1