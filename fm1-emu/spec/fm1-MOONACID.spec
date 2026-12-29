# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer

Name: fm1-MOONACID
Version: 2.3.0
Release: 1%{?dist}
Summary: TB-303 Acid Bass + Rave Synth + 808/909 Drums groovebox firmware for M-VAVE FM-1 (FM-1_701) with 27-key CHOP remix engine, Acid DJ Auto-Mix, and Neon Blob UI.
License: GPL-3.0
URL: https://github.com/guilhermeprimata/moonacid
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/moonacid-2.3.0.fwsc

%description
TB-303 Acid Bass + Rave Synth + 808/909 Drums groovebox firmware for M-VAVE FM-1 (FM-1_701) with 27-key CHOP remix engine, Acid DJ Auto-Mix, and Neon Blob UI.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Tue Dec 29 2026 Yann Collette <ycollette.nospam@free.fr> - 2.3.0-1
- update to Tue Dec 29 2026-1