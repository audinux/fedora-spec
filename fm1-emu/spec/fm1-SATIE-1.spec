# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-SATIE-1.webp

Name: fm1-SATIE-1
Version: 0.1.3
Release: 1.beta%{?dist}
Summary: Erik. Evolved. Ten Satie pieces become an evolving electronic soundtrack in five moods. Choose a tune, set the pace and blend Solo, Duet or Trio. Shape each instrument, add vinyl colour and synced delay, or simply let it play. GLO opens the quick guide.
License: GPL-3.0
URL: https://github.com/OCKM-STUDIO/SATIE-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/satie1-0.1.3-beta.fwsc

%description
Erik. Evolved. Ten Satie pieces become an evolving electronic soundtrack in five moods. Choose a tune, set the pace and blend Solo, Duet or Trio. Shape each instrument, add vinyl colour and synced delay, or simply let it play. GLO opens the quick guide.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.3-1.beta
- update to Wed Dec 30 2026-1